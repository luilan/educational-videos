"""Measuring it honestly: our model vs GPT-2 small on held-out TinyStories, and a small grammar test.

    python measure.py MODEL.pt [OUT.json]     # ~20 minutes; default OUT measure.json

1. Loss per character on the test set (the TinyStories validation file, never trained on): 300 stories, each scored
   in full by both models with their own tokenizers (our 4,096-piece BPE; GPT-2's 50,257), loss summed over the story's
   tokens after the first and divided by the story's characters after the first token. Also bits per character.
2. Grammar: 240 minimal pairs in TinyStories-style English, a correct and an incorrect sentence that differ in one
   place, in four kinds (subject-verb agreement, pronoun after a named girl or boy, a/an, past tense after "Yesterday").
   A model "passes" a pair if it gives the correct sentence the higher probability (lower total loss).
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(12)
MODEL = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "measure.json"
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
EOT = tk.token_to_id("<|endoftext|>")
ck = torch.load(MODEL, weights_only=False)
ours = GPT(Config(**ck["config"])); ours.load_state_dict(ck["state"] if "state" in ck else ck["model"]); ours.eval()
g2tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
g2 = GPT2LMHeadModel.from_pretrained("openai-community/gpt2").eval()


def our_loss(text):
    ids = [EOT] + tk.encode(text).ids
    ids = ids[:ours.c.ctx]
    x = torch.tensor([ids])
    with torch.no_grad():
        logits, _ = ours(x[:, :-1])
        return float(torch.nn.functional.cross_entropy(logits[0], x[0, 1:], reduction="sum")), tk.decode(ids[1:])


def gpt2_loss(text):
    ids = [g2tok.eos_token_id] + g2tok(text).input_ids
    ids = ids[:1024]
    x = torch.tensor([ids])
    with torch.no_grad():
        logits = g2(x).logits
        return float(torch.nn.functional.cross_entropy(logits[0, :-1], x[0, 1:], reduction="sum")), g2tok.decode(ids[1:])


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
res = {"model": MODEL, "params": ours.n_params(False), "test_stories": len(test)}
for name, fn in (("ours", our_loss), ("gpt2", gpt2_loss)):
    tot, chars = 0.0, 0
    for s in test:
        l, covered = fn(s)
        tot += l; chars += len(covered)
    res[name] = {"loss_per_char": tot / chars, "bits_per_char": tot / chars / math.log(2)}
    print(f"{name}: {tot / chars:.4f} nats per character = {tot / chars / math.log(2):.3f} bits", flush=True)

# grammar minimal pairs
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
gram = {}
for name, fn in (("ours", our_loss), ("gpt2", gpt2_loss)):
    by = {}
    for kind, good, bad in pairs:
        ok = fn(good)[0] < fn(bad)[0]
        by.setdefault(kind, []).append(ok)
    gram[name] = {k: float(np.mean(v)) for k, v in by.items()}
    gram[name]["all"] = float(np.mean([x for v in by.values() for x in v]))
    print(f"{name} grammar: " + ", ".join(f"{k} {v * 100:.0f}%" for k, v in gram[name].items()), flush=True)
res["grammar"] = gram
res["pairs_examples"] = [p for p in pairs[::60]]
json.dump(res, open(OUT, "w"), indent=1)
