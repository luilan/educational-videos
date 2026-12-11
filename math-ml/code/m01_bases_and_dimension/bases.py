"""Bases and dimension: how many independent directions does a set of vectors really use?

    pip install -r requirements.txt
    python bases.py            # writes results.json

1. By hand: three vectors in 3-D where the third is the sum of the first two span only a plane (rank 2).
2. GPT-2's token embeddings: 50,257 vectors of 768 numbers. Their rank, and how many directions hold 90% / 99% of
   their variation (PCA on the centred matrix), compared with random vectors of the same shape.
"""
import json

import numpy as np
import torch
from transformers import GPT2Model

res = {}

# 1. by hand
V = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2]], dtype=float)
s = np.linalg.svd(V, compute_uv=False)
res["hand"] = {"vectors": V.tolist(), "rank": int(np.linalg.matrix_rank(V)), "singular_values": s.round(6).tolist()}
print("hand example: rank", res["hand"]["rank"], "singular values", s.round(4))


def directions(X):
    """rank, and the number of principal directions holding 50/90/99% of the variance of the centred rows"""
    Xc = X - X.mean(0)
    s = np.linalg.svd(Xc, compute_uv=False)
    var = s ** 2 / (s ** 2).sum()
    cum = np.cumsum(var)
    need = {p: int(np.searchsorted(cum, p / 100) + 1) for p in (50, 90, 99)}
    rank = int((s > s[0] * X.shape[1] * np.finfo(np.float32).eps).sum())
    pr = float((s ** 2).sum() ** 2 / (s ** 4).sum())           # participation ratio: an "effective dimension"
    return {"rank": rank, "need": need, "participation_ratio": round(pr, 1), "top1_share": round(float(var[0]), 4),
            "cumulative": cum.round(5).tolist()}                 # share of variance in the first k directions


# 2. GPT-2 embeddings vs random
W = GPT2Model.from_pretrained("openai-community/gpt2").wte.weight.detach().numpy().astype(np.float64)
print("GPT-2 embeddings:", W.shape)
res["gpt2"] = directions(W)
res["gpt2"]["shape"] = list(W.shape)
from transformers import GPT2TokenizerFast
cat = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")(" cat").input_ids[0]
res["cat"] = {"token_id": cat, "first4": [round(float(x), 3) for x in W[cat, :4]]}
print("' cat' is token", cat, "; its first four numbers:", res["cat"]["first4"])
res["gpt2"]["mean_norm_over_avg_norm"] = round(float(np.linalg.norm(W.mean(0)) / np.linalg.norm(W, axis=1).mean()), 3)
rng = np.random.default_rng(0)
R = rng.standard_normal(W.shape) * W.std()
res["random"] = directions(R)
for k in ("gpt2", "random"):
    d = res[k]
    print(f"{k:7s} rank {d['rank']}, directions for 50/90/99%: {d['need'][50]}/{d['need'][90]}/{d['need'][99]}, "
          f"effective dimension {d['participation_ratio']}, top direction {d['top1_share'] * 100:.1f}%")
print("length of the average embedding / average length:", res["gpt2"]["mean_norm_over_avg_norm"])
json.dump(res, open("results.json", "w"), indent=1)
