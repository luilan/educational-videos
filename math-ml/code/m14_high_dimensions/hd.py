"""High dimensions: random vectors are nearly orthogonal, lengths concentrate, and a lot fits.

    pip install -r requirements.txt
    python hd.py             # writes results.json (a minute or two on a CPU)

1. Cosine similarity between pairs of random Gaussian vectors in d = 2, 10, 100, 768, 10,000: its spread is about
   1/sqrt(d); share of pairs within +-0.1 of a right angle.
2. Lengths concentrate: |x| / sqrt(d) for random vectors, its spread for each d.
3. GPT-2 small's token embeddings: cosine between random pairs of tokens (raw and after removing the average vector),
   and a few named pairs.
4. How many nearly orthogonal directions fit: for N random unit vectors in 768 dimensions, the largest |cosine| between
   any two, for N = 768, 10,000 and 50,257 (as many as GPT-2 has tokens).
"""
import json

import numpy as np
import torch
from transformers import GPT2Model, GPT2TokenizerFast

rng = np.random.default_rng(0)
res = {}


def unit(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


# 1-2. random vectors
rows = []
for d in (2, 10, 100, 768, 10000):
    a = rng.standard_normal((20000, d)).astype(np.float32); b = rng.standard_normal((20000, d)).astype(np.float32)
    cos = (unit(a) * unit(b)).sum(1)
    ln = np.linalg.norm(a, axis=1) / np.sqrt(d)
    hist, edges = np.histogram(cos, bins=40, range=(-1, 1))
    rows.append({"d": d, "cos_std": float(cos.std()), "theory": float(1 / np.sqrt(d)), "within_0.1": float((np.abs(cos) < 0.1).mean()),
                 "len_mean": float(ln.mean()), "len_std": float(ln.std()), "hist": (hist / hist.sum()).tolist()})
    print(f"d {d:5d}: cosine spread {cos.std():.4f} (1/sqrt(d) = {1 / np.sqrt(d):.4f}), |cos| < 0.1 for {(np.abs(cos) < 0.1).mean() * 100:5.1f}% of pairs; "
          f"length/sqrt(d) {ln.mean():.3f} +- {ln.std():.3f}")
res["random"] = rows
res["shell_99"] = {str(d): float(1 - 0.99 ** d) for d in (2, 10, 100, 768)}
print("share of a ball's volume in its outer 1% shell:", {d: round(v, 4) for d, v in res["shell_99"].items()})

# 3. GPT-2 embeddings
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
E = GPT2Model.from_pretrained("openai-community/gpt2").wte.weight.detach().numpy().astype(np.float32)
i = rng.integers(0, len(E), 200000); j = rng.integers(0, len(E), 200000)
keep = i != j
raw = (unit(E[i[keep]]) * unit(E[j[keep]])).sum(1)
Ec = E - E.mean(0)
cen = (unit(Ec[i[keep]]) * unit(Ec[j[keep]])).sum(1)
pairs = [(" cat", " dog"), (" king", " queen"), (" Monday", " Tuesday"), (" cat", " Tuesday"), (" the", " The")]
named = []
for x, y in pairs:
    a, b = tok(x).input_ids, tok(y).input_ids
    assert len(a) == 1 and len(b) == 1
    named.append({"a": x, "b": y, "raw": float(unit(E[a[0]]) @ unit(E[b[0]])), "centred": float(unit(Ec[a[0]]) @ unit(Ec[b[0]]))})
res["gpt2"] = {"raw_mean": float(raw.mean()), "raw_std": float(raw.std()), "centred_mean": float(cen.mean()), "centred_std": float(cen.std()),
               "random_768_std": float(1 / np.sqrt(768)), "named": named,
               "hist_raw": (np.histogram(raw, bins=40, range=(-1, 1))[0] / len(raw)).tolist(),
               "hist_centred": (np.histogram(cen, bins=40, range=(-1, 1))[0] / len(cen)).tolist()}
print(f"GPT-2 random token pairs: raw cosine {raw.mean():.3f} +- {raw.std():.3f}; centred {cen.mean():.3f} +- {cen.std():.3f} "
      f"(random 768-d vectors: 0 +- {1 / np.sqrt(768):.3f})")
for n_ in named:
    print(f"  {n_['a']!r} vs {n_['b']!r}: raw {n_['raw']:.3f}, centred {n_['centred']:.3f}")

# 4. how many nearly orthogonal directions
pack = []
for N in (768, 10000, 50257):
    U = unit(rng.standard_normal((N, 768))).astype(np.float32)
    Ut = torch.from_numpy(U)
    mx = 0.0
    for s in range(0, N, 2048):
        G = Ut[s:s + 2048] @ Ut.T
        r = torch.arange(s, min(s + 2048, N))
        G[r - s, r] = 0
        mx = max(mx, float(G.abs().max()))
    pack.append({"N": N, "max_abs_cos": mx, "angle_deg": float(np.degrees(np.arccos(mx)))})
    print(f"{N:6d} random directions in 768-d: largest |cosine| between any two {mx:.3f} (all angles at least {np.degrees(np.arccos(mx)):.1f} degrees)")
res["packing"] = pack
json.dump(res, open("results.json", "w"), indent=1)
