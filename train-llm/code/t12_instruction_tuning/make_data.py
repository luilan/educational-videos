"""Instruction tuning, part 1: build a small instruction dataset from the stories themselves.

    python make_data.py      # writes data/train.jsonl (20,000), data/test.jsonl (300), data/prefs.jsonl (2,000); a few minutes

Each example: an instruction "Write a story that uses the words: W1, W2, W3." and a story that really uses them. The
three words are content words of the story itself (letters only, at least 3 characters, not among the 150 most common
words of TinyStories, and not names), so the instruction is always satisfiable. Training examples come from training
stories 2,000,000-2,020,000 (the big run of episode 9 reads random windows of the whole file, so it has seen some of
them as plain text, not as instructions); test prompts come from the validation file, never trained on.
"""
import json
import random
import re
from collections import Counter
from pathlib import Path

D = Path("/data/videos/datasets/tinystories")
Path("data").mkdir(exist_ok=True)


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


counts = Counter()
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i >= 200000:
        break
    counts.update(w.lower() for w in re.findall(r"[A-Za-z]+", s))
common = {w for w, _ in counts.most_common(150)}
capital_only = {w for w in counts}            # names: words that never appear lower-case are filtered below
lower_seen = Counter()
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i >= 200000:
        break
    lower_seen.update(re.findall(r"\b[a-z]+\b", s))
rng = random.Random(0)


def example(s):
    ws = sorted({w for w in re.findall(r"\b[a-z]+\b", s) if len(w) >= 3 and w not in common and lower_seen[w] >= 20})
    if len(ws) < 3:
        return None
    pick = rng.sample(ws, 3)
    return {"prompt": f"Write a story that uses the words: {', '.join(pick)}.", "words": pick, "response": s}


train, test = [], []
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i < 2_000_000:
        continue
    if len(train) >= 20000:
        break
    e = example(s)
    if e and len(s) < 1000:
        train.append(e)
for s in stories(D / "TinyStoriesV2-GPT4-valid.txt"):
    if len(test) >= 300:
        break
    e = example(s)
    if e:
        test.append(e)
prefs = []                                    # prompts for preference tuning (episode 13): stories the SFT never saw
for i, s in enumerate(stories(D / "TinyStoriesV2-GPT4-train.txt")):
    if i < 2_100_000:
        continue
    if len(prefs) >= 2000:
        break
    e = example(s)
    if e and len(s) < 1000:
        prefs.append(e)
for name, rows in (("train", train), ("test", test), ("prefs", prefs)):
    with open(f"data/{name}.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
print(len(train), len(test), train[0]["prompt"], "|", test[0]["prompt"])
