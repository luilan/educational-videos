"""What it learned, and what it didn't: does the model keep characters straight, and does it copy its training data?

    python learned.py MODEL.pt [OUT.json]     # needs index13.py's index; ~15 minutes

1. Consistency: 200 prompts that introduce a named girl or boy ("Once upon a time, there was a girl named Lily.");
   the model continues for 120 tokens (temperature 0.8, top-50). We count: is the name used again; the share of the
   continuation's he/she pronouns that match the character (first sentence after the prompt mentioning only them).
2. Copying: 200 samples from the bare prompt "Once upon a time" (150 tokens each). For every 13-token window of a
   sample, is it somewhere in the 546M-token training data? Compared with the same measure for 200 test stories that
   no model was trained on (people and GPT-4 wrote them independently, so overlap there is just how formulaic the
   stories are). Also the longest stretch of a sample found verbatim in training.
"""
import json
import random
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(12)
MODEL = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "learned.json"
IDX = np.load("/data/videos/datasets/tinystories/tok4096/train13.npy", mmap_mode="r")
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
EOT = tk.token_to_id("<|endoftext|>")
ck = torch.load(MODEL, weights_only=False)
m = GPT(Config(**ck["config"])); m.load_state_dict(ck["state"] if "state" in ck else ck["model"]); m.eval()
K, P = 13, np.uint64(1000003)


def windows(ids):
    ids = np.array(ids, dtype=np.uint64)
    n = len(ids) - K + 1
    if n <= 0:
        return np.zeros(0, dtype=np.uint64)
    h = np.zeros(n, dtype=np.uint64)
    for k in range(K):
        h *= P
        h += ids[k:k + n]
    return h


def in_train(h):
    pos = np.searchsorted(IDX, h)
    pos = np.minimum(pos, len(IDX) - 1)
    return IDX[pos] == h


def gen(prompt_ids, n, seed):
    torch.manual_seed(seed)
    out = m.generate(torch.tensor([prompt_ids]), n, temperature=0.8, top_k=50)
    ids = out[0, len(prompt_ids):].tolist()
    if EOT in ids:
        ids = ids[:ids.index(EOT)]
    return ids


rng = random.Random(0)
GIRLS = ["Lily", "Mia", "Anna", "Sue", "Lucy", "Amy", "Ella", "Zoe"]
BOYS = ["Tom", "Ben", "Max", "Sam", "Tim", "Jack", "Leo", "Joe"]
cons = []
for i in range(200):
    girl = i % 2 == 0
    name = rng.choice(GIRLS if girl else BOYS)
    prompt = f"Once upon a time, there was a {'girl' if girl else 'boy'} named {name}."
    ids = gen([EOT] + tk.encode(prompt).ids, 120, i)
    text = tk.decode(ids)
    words = [w.strip(".,!?\"'").lower() for w in text.split()]
    she, he = words.count("she") + words.count("her"), words.count("he") + words.count("him") + words.count("his")
    right, wrong = (she, he) if girl else (he, she)
    cons.append({"name": name, "girl": girl, "name_again": name in text, "right_pronouns": right, "wrong_pronouns": wrong,
                 "text": text[:300]})
name_again = float(np.mean([c["name_again"] for c in cons]))
pr = sum(c["right_pronouns"] for c in cons) / max(1, sum(c["right_pronouns"] + c["wrong_pronouns"] for c in cons))
print(f"consistency: name used again in {name_again * 100:.0f}% of continuations; pronouns matching the character {pr * 100:.1f}%", flush=True)

samples = [gen([EOT] + tk.encode("Once upon a time").ids, 150, 1000 + i) for i in range(200)]


def overlap(seqs):
    hits, tot, longest = 0, 0, []
    for ids in seqs:
        h = windows(ids)
        if len(h) == 0:
            continue
        f = in_train(h)
        hits += int(f.sum()); tot += len(f)
        run = best = 0
        for x in f:                                  # longest run of consecutive matching windows
            run = run + 1 if x else 0
            best = max(best, run)
        longest.append(best + K - 1 if best else 0)
    return hits / tot, float(np.mean(longest)), int(max(longest))


def stories(path):
    buf = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == "<|endoftext|>":
                s = "".join(buf).strip(); buf = []
                if s:
                    yield s
            else:
                buf.append(line)


test = [tk.encode(s).ids[:150] for s in rng.sample(list(stories("/data/videos/datasets/tinystories/TinyStoriesV2-GPT4-valid.txt")), 200)]
s_share, s_mean_long, s_max_long = overlap(samples)
t_share, t_mean_long, t_max_long = overlap(test)
print(f"13-token windows found in training: model samples {s_share * 100:.1f}% (longest copied run: mean {s_mean_long:.0f}, max {s_max_long} tokens); "
      f"unseen test stories {t_share * 100:.1f}% (mean {t_mean_long:.0f}, max {t_max_long})", flush=True)
res = {"model": MODEL, "consistency": {"name_again": name_again, "pronoun_match": pr, "examples": cons[:6]},
       "copying": {"samples": {"share": s_share, "mean_longest": s_mean_long, "max_longest": s_max_long},
                   "test_stories": {"share": t_share, "mean_longest": t_mean_long, "max_longest": t_max_long},
                   "example_sample": tk.decode(samples[0])}}
json.dump(res, open(OUT, "w"), indent=1)
