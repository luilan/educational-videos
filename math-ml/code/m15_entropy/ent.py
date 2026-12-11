"""Entropy and cross-entropy: how many bits a prediction costs; compression = prediction.

    pip install -r requirements.txt
    python ent.py            # writes results.json (a few minutes on a CPU)

1. By hand: entropy of a fair coin (1 bit), a 90/10 coin, a fair die.
2. Tiny Shakespeare, first 90% for fitting, last 10% held out. Cross-entropy on the held-out text, in bits per
   character, of: a uniform guess over the 65 characters; character frequencies (unigram); the previous character
   (bigram, add-one smoothing); the previous two characters (trigram, add-one); GPT-2 small (bits per token converted to
   bits per character).
3. General-purpose compressors on the same held-out text: gzip, bz2, xz, in bits per character.
"""
import bz2
import gzip
import json
import lzma

import numpy as np
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
res = {}
H = lambda p: float(-(np.array(p) * np.log2(np.array(p))).sum())
res["hand"] = {"fair_coin": H([0.5, 0.5]), "coin_90_10": H([0.9, 0.1]), "die": H([1 / 6] * 6)}
print("entropy: fair coin", res["hand"]["fair_coin"], "bits; 90/10 coin", round(res["hand"]["coin_90_10"], 4), "; die", round(res["hand"]["die"], 4))

text = open("tiny_shakespeare.txt").read()
cut = int(0.9 * len(text))
tr, ho = text[:cut], text[cut:]
chars = sorted(set(text)); V = len(chars); idx = {c: i for i, c in enumerate(chars)}
a = np.array([idx[c] for c in tr]); b = np.array([idx[c] for c in ho])
rows = {"uniform": float(np.log2(V))}
f = np.bincount(a, minlength=V) + 1.0; f /= f.sum()
rows["unigram"] = float(-np.log2(f[b]).mean())
rows["unigram_entropy_train"] = H(f)
C2 = np.ones((V, V)); np.add.at(C2, (a[:-1], a[1:]), 1); P2 = C2 / C2.sum(1, keepdims=True)
rows["bigram"] = float(-np.log2(P2[b[:-1], b[1:]]).mean())
C3 = np.ones((V, V, V)); np.add.at(C3, (a[:-2], a[1:-1], a[2:]), 1); P3 = C3 / C3.sum(2, keepdims=True)
rows["trigram"] = float(-np.log2(P3[b[:-2], b[1:-1], b[2:]]).mean())

tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
model = GPT2LMHeadModel.from_pretrained("openai-community/gpt2").eval()
ids = tok(ho, return_tensors="pt").input_ids[0]
nll, n = 0.0, 0
with torch.no_grad():
    for s in range(0, len(ids) - 1, 1024):
        x = ids[s:s + 1024]
        if len(x) < 2:
            continue
        out = model(x[None], labels=x[None])
        nll += out.loss.item() * (len(x) - 1); n += len(x) - 1
bits_tok = nll / n / np.log(2)
rows["gpt2_bits_per_token"] = bits_tok
rows["gpt2_chars_per_token"] = len(ho) / len(ids)
rows["gpt2"] = bits_tok * n / len(ho)
rows["gpt2_note"] = "first token of each 1024-token window has no context; bits counted over predicted tokens, divided by all characters"
raw = ho.encode()
for name, fn in (("gzip", lambda d: gzip.compress(d, 9)), ("bz2", lambda d: bz2.compress(d, 9)), ("xz", lambda d: lzma.compress(d, preset=9))):
    rows[name] = len(fn(raw)) * 8 / len(ho)
res["bits_per_char"] = rows
res["heldout_chars"] = len(ho)
res["heldout_tokens"] = int(len(ids))
for k in ("uniform", "unigram", "bigram", "trigram", "gzip", "bz2", "xz", "gpt2"):
    print(f"{k:8s}: {rows[k]:.3f} bits per character")
print(f"GPT-2: {bits_tok:.3f} bits per token, {rows['gpt2_chars_per_token']:.2f} characters per token, {len(ids):,} tokens")
json.dump(res, open("results.json", "w"), indent=1)
