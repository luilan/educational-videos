"""Cleaning and deduplication, part 1: how dirty is TinyStories?

    python scan.py [DATA_DIR]   # writes scan.json and keep_ids.npy (~10 minutes)

For every training story we compute:
- an exact hash (the raw text) and a normalised hash (lower-case, letters and digits only): exact and near-exact copies;
- near duplicates with MinHash (64 hashes of word 5-grams) and banding (16 bands x 4 rows) on all stories, confirmed by
  Jaccard similarity >= 0.8 on the shingles: stories that are the same story with small changes;
- quality flags: very short (< 40 words), unfinished (does not end with . ! ? or a closing quote), contains characters
  that are not plain text (outside ASCII and the usual curly quotes and dashes), or repeats one sentence 3+ times;
- overlap with the test set: training stories whose normalised hash appears in the validation file.
keep_ids.npy lists the stories kept by the cleaned dataset (first copy of each duplicate group, no quality flags).
"""
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

D = Path(sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories")
SEP = "<|endoftext|>"
ALLOWED = set(map(chr, range(32, 127))) | set("\n\t“”‘’–—…")


def stories(path):
    buf = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == SEP:
                s = "".join(buf).strip()
                if s:
                    yield s
                buf = []
            else:
                buf.append(line)
    s = "".join(buf).strip()
    if s:
        yield s


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


H = lambda s: hashlib.blake2b(s.encode(), digest_size=8).digest()
rng = np.random.default_rng(0)
P = (1 << 61) - 1
A = rng.integers(1, P, 64, dtype=np.uint64); B = rng.integers(0, P, 64, dtype=np.uint64)


def minhash(words):
    sh = {hash(" ".join(words[i:i + 5])) & 0xFFFFFFFF for i in range(max(1, len(words) - 4))}
    x = np.array(list(sh), dtype=np.uint64)[:, None]
    return ((x * A + B) % P).min(0), sh


valid_norm = {H(norm(s)) for s in stories(D / "TinyStoriesV2-GPT4-valid.txt")}
exact, normh = {}, {}
flags = Counter()
bad = []
buckets = defaultdict(list)
shingles = {}
n = 0
dup_exact, dup_norm, test_overlap = [], [], []
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    n += 1
    he, hn = H(s), H(norm(s))
    if he in exact:
        dup_exact.append(i)
    else:
        exact[he] = i
    if hn in normh:
        dup_norm.append(i)
    else:
        normh[hn] = i
    if hn in valid_norm:
        test_overlap.append(i)
    w = s.split()
    f = []
    if len(w) < 40:
        f.append("short")
    if not re.search(r"[.!?][\"”’']?\s*$", s):
        f.append("unfinished")
    if any(ch not in ALLOWED for ch in s):
        f.append("odd_chars")
    sents = [x.strip().lower() for x in re.split(r"[.!?]", s) if len(x.split()) >= 4]
    if sents and Counter(sents).most_common(1)[0][1] >= 3:
        f.append("repeats")
    for x in f:
        flags[x] += 1
    if f:
        bad.append(i)
    if i % 500000 == 0:
        print(f"{i:,} stories scanned", flush=True)
print(f"{n:,} stories; exact duplicates {len(dup_exact):,}; normalised duplicates {len(dup_norm):,}; in the test set {len(test_overlap):,}")
print("quality flags:", dict(flags), f"(any: {len(bad):,})", flush=True)

# near duplicates with MinHash LSH (second pass, stories that are not already normalised duplicates)
dupset = set(dup_norm)
sigs_band = defaultdict(list)
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i in dupset:
        continue
    w = norm(s).split()
    sig, _ = minhash(w)
    for b in range(16):
        sigs_band[(b, sig[b * 4:(b + 1) * 4].tobytes())].append(i)
    if i % 500000 == 0:
        print(f"minhash {i:,}", flush=True)
cands = set()
for ids in sigs_band.values():
    if 1 < len(ids) <= 50:
        for j in ids[1:]:
            cands.add((ids[0], j))
need = {x for pair in cands for x in pair}
text = {}
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i in need:
        w = norm(s).split()
        text[i] = {" ".join(w[k:k + 5]) for k in range(max(1, len(w) - 4))}
near = set()
examples = []
for a, b in cands:
    ja = len(text[a] & text[b]) / len(text[a] | text[b])
    if ja >= 0.8:
        near.add(b)
        if len(examples) < 5:
            examples.append((a, b, ja))
print(f"near duplicates (Jaccard >= 0.8 on 5-word shingles): {len(near):,} from {len(cands):,} candidate pairs")
drop = set(dup_norm) | near | set(bad) | set(test_overlap)
keep = np.array([i for i in range(n) if i not in drop], dtype=np.int32)
np.save("keep_ids.npy", keep)
res = {"stories": n, "exact_dups": len(dup_exact), "norm_dups": len(dup_norm), "near_dups": len(near),
       "test_overlap": len(test_overlap), "flags": dict(flags), "flagged_any": len(bad), "kept": int(len(keep)),
       "removed": n - int(len(keep)), "near_examples": examples, "candidate_pairs": len(cands)}
json.dump(res, open("scan.json", "w"), indent=1)
print(f"kept {len(keep):,} of {n:,} ({len(keep) / n * 100:.2f}%)")
