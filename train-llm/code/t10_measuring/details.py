"""Details behind measure.json: per-token vs per-character numbers, and which grammar pairs our model gets wrong.

    python details.py MODEL.pt [OUT.json]     # ~1 minute; default OUT details.json

Rebuilds exactly the same 300 test stories and 240 pairs as measure.py (same seed and order of random calls).
"""
import json
import math
import random
import sys
from pathlib import Path

import torch
from tokenizers import Tokenizer
from transformers import GPT2TokenizerFast

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(4)
MODEL = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "details.json"
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
EOT = tk.token_to_id("<|endoftext|>")
ck = torch.load(MODEL, weights_only=False)
ours = GPT(Config(**ck["config"])); ours.load_state_dict(ck["state"] if "state" in ck else ck["model"]); ours.eval()
g2tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")


def our_loss(text):
    ids = ([EOT] + tk.encode(text).ids)[:ours.c.ctx]
    x = torch.tensor([ids])
    with torch.no_grad():
        logits, _ = ours(x[:, :-1])
        return float(torch.nn.functional.cross_entropy(logits[0], x[0, 1:], reduction="sum")), len(ids) - 1, tk.decode(ids[1:])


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


rng = random.Random(0)
test = [s for s in stories("/data/videos/datasets/tinystories/TinyStoriesV2-GPT4-valid.txt")]
test = [s for s in rng.sample(test, 600) if len(tk.encode(s).ids) < ours.c.ctx - 1][:300]
tot = toks = chars = g2toks = 0
for s in test:
    l, n, covered = our_loss(s)
    tot += l; toks += n; chars += len(covered); g2toks += len(g2tok(s).input_ids)
res = {"model": MODEL, "our_tokens": toks, "chars": chars, "gpt2_tokens": g2toks,
       "our_chars_per_token": chars / toks, "gpt2_chars_per_token": chars / g2toks,
       "our_loss_per_token": tot / toks, "our_perplexity": math.exp(tot / toks), "our_loss_per_char": tot / chars}
print(json.dumps(res, indent=1), flush=True)

# same pairs as measure.py
G, B_ = ["Lily", "Anna", "Mia", "Sue", "Amy", "Lucy"], ["Tom", "Ben", "Max", "Sam", "Tim", "Jack"]
ANIMALS = [("dog", "dogs"), ("cat", "cats"), ("bird", "birds"), ("frog", "frogs"), ("bunny", "bunnies"), ("duck", "ducks")]
VERBS = [("runs", "run"), ("jumps", "jump"), ("sings", "sing"), ("plays", "play"), ("sleeps", "sleep")]
AN = ["apple", "egg", "orange", "elephant", "ant", "owl", "ice cream", "umbrella"]
A = ["ball", "cake", "dog", "tree", "hat", "box", "kite", "car"]
PAST = [("played", "play"), ("jumped", "jump"), ("walked", "walk"), ("laughed", "laugh"), ("looked", "look")]
pairs = []
for _ in range(60):
    (s, p), (v1, v2) = rng.choice(ANIMALS), rng.choice(VERBS)
    if rng.random() < 0.5:
        pairs.append(("agreement", f"The little {s} {v1} in the park.", f"The little {s} {v2} in the park."))
    else:
        pairs.append(("agreement", f"The little {p} {v2} in the park.", f"The little {p} {v1} in the park."))
for _ in range(60):
    if rng.random() < 0.5:
        n = rng.choice(G); pairs.append(("pronoun", f"{n} was a happy girl. She liked to play.", f"{n} was a happy girl. He liked to play."))
    else:
        n = rng.choice(B_); pairs.append(("pronoun", f"{n} was a happy boy. He liked to play.", f"{n} was a happy boy. She liked to play."))
for _ in range(60):
    n = rng.choice(G + B_)
    if rng.random() < 0.5:
        w = rng.choice(AN); pairs.append(("a/an", f"{n} saw an {w} on the table.", f"{n} saw a {w} on the table."))
    else:
        w = rng.choice(A); pairs.append(("a/an", f"{n} saw a {w} on the table.", f"{n} saw an {w} on the table."))
for _ in range(60):
    n = rng.choice(G + B_); (v1, v2) = rng.choice(PAST)
    pairs.append(("past tense", f"Yesterday, {n} {v1} with a friend.", f"Yesterday, {n} {v2} with a friend."))
fails = []
for kind, good, bad in pairs:
    lg, lb = our_loss(good)[0], our_loss(bad)[0]
    if lg >= lb:
        fails.append({"kind": kind, "good": good, "bad": bad, "margin": lb - lg})
res["failures"] = fails
res["unique_failures"] = sorted({(f["kind"], f["good"], f["bad"]) for f in fails})
for f in res["unique_failures"]:
    print(f)
json.dump(res, open(OUT, "w"), indent=1)
