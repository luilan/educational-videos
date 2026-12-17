"""Getting the data: what is actually inside TinyStories?

    python data.py [DATA_DIR]   # default /data/videos/datasets/tinystories; writes results.json (a few minutes)

Download (2.2 GB + 22 MB, CDLA-Sharing-1.0):
    https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-train.txt
    https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-valid.txt
Stories are separated by the line <|endoftext|>.

We measure: number of stories and characters; story length distribution (words); vocabulary (distinct lower-case
words) and how much of the text the most common words cover; the most common first words of stories; characters
outside plain ASCII; and we fix the validation file as our untouched test set.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

D = Path(sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories")
SEP = "<|endoftext|>"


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


res = {}
for split in ("train", "valid"):
    p = D / f"TinyStoriesV2-GPT4-{split}.txt"
    n, chars, lens, nonascii = 0, 0, [], Counter()
    words = Counter()
    openings = Counter()
    for s in stories(p):
        n += 1
        chars += len(s)
        w = re.findall(r"[a-zA-Z']+", s)
        lens.append(len(w))
        if split == "train":
            words.update(x.lower() for x in w)
            openings[" ".join(w[:4])] += 1
            for ch in s:
                if ord(ch) > 127:
                    nonascii[ch] += 1
    lens = np.array(lens)
    row = {"bytes": p.stat().st_size, "stories": n, "chars": chars, "words": int(lens.sum()),
           "len_mean": float(lens.mean()), "len_median": float(np.median(lens)), "len_p5": float(np.percentile(lens, 5)),
           "len_p95": float(np.percentile(lens, 95)), "len_max": int(lens.max()),
           "len_hist": np.histogram(lens, bins=40, range=(0, 800))[0].tolist()}
    if split == "train":
        tot = sum(words.values())
        freq = np.array(sorted(words.values(), reverse=True))
        cum = np.cumsum(freq) / tot
        row.update({"vocab": len(words), "top_words": words.most_common(20),
                    "cover": {str(k): float(cum[k - 1]) for k in (10, 100, 1000, 5000, 10000)},
                    "words_for_99": int(np.searchsorted(cum, 0.99) + 1),
                    "seen_once": int(sum(1 for v in words.values() if v == 1)),
                    "top_openings": openings.most_common(10),
                    "once_upon_share": sum(v for k, v in openings.items() if k.startswith("Once upon a time")) / n,
                    "nonascii_chars": sum(nonascii.values()), "nonascii_top": nonascii.most_common(10)})
    res[split] = row
    print(f"{split}: {row['bytes'] / 1e6:,.0f} MB, {n:,} stories, {chars / 1e6:,.0f}M characters, {lens.sum() / 1e6:,.1f}M words; "
          f"story length median {row['len_median']:.0f} words (5-95%: {row['len_p5']:.0f}-{row['len_p95']:.0f}, max {row['len_max']})", flush=True)
t = res["train"]
print(f"vocabulary {t['vocab']:,} distinct words; top 10 cover {t['cover']['10'] * 100:.1f}%, top 1000 {t['cover']['1000'] * 100:.1f}%; "
      f"{t['words_for_99']:,} words cover 99%; {t['seen_once']:,} words appear once")
print("top words:", t["top_words"][:12])
print(f"'Once upon a time' opens {t['once_upon_share'] * 100:.1f}% of stories; top openings:", t["top_openings"][:6])
print(f"non-ASCII characters: {t['nonascii_chars']:,} ({t['nonascii_chars'] / t['chars'] * 100:.3f}%), most common:", t["nonascii_top"][:8])
json.dump(res, open("results.json", "w"), indent=1, ensure_ascii=False)

# an example story to show on screen: the shortest-but-one-paragraph-or-more story of 380-560 characters among the
# first 200 validation stories
first = []
for s in stories(D / "TinyStoriesV2-GPT4-valid.txt"):
    first.append(s)
    if len(first) == 200:
        break
res["example_story"] = [s for s in sorted(first, key=len) if 380 < len(s) < 560][0]
json.dump(res, open("results.json", "w"), indent=1, ensure_ascii=False)
