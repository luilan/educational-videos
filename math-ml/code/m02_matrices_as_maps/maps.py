"""Matrices as maps: what a matrix does to space, and what an attention head's low-rank matrix can see.

    pip install -r requirements.txt
    python maps.py            # writes results.json

1. By hand: 2x2 matrices on the unit square. The determinant is the factor by which areas change; determinant 0
   means the square is squashed onto a line (rank 1). A product of matrices = doing one map after the other.
2. GPT-2 layer 0: each of the 12 heads scores query token x against key token y with x · W_Q W_K^T · y, where W_Q and
   W_K are 768x64. So W_Q W_K^T is a 768x768 matrix of rank at most 64. We measure its rank and how much of the
   (layer-normed) token embeddings' variation lies in the 64 directions the head's keys read, vs a random
   64-direction subspace (expected 64/768 = 8.3%).
"""
import json

import numpy as np
import torch
from transformers import GPT2Model

res = {}

# 1. by hand
mats = {"shear": [[1, 1], [0, 1]], "rotate 90°": [[0, -1], [1, 0]], "stretch": [[2, 0], [0, 1.5]],
        "squash (rank 1)": [[1, 2], [0.5, 1]]}
res["hand"] = {}
for name, M in mats.items():
    M = np.array(M, dtype=float)
    res["hand"][name] = {"matrix": M.tolist(), "det": round(float(np.linalg.det(M)), 6), "rank": int(np.linalg.matrix_rank(M))}
    print(f"{name:16s} det {np.linalg.det(M):6.2f}  rank {np.linalg.matrix_rank(M)}")
A, B = np.array(mats["shear"], float), np.array(mats["rotate 90°"], float)
x = np.array([1.0, 2.0])
res["compose"] = {"x": x.tolist(), "B_x": (B @ x).tolist(), "A_B_x": (A @ (B @ x)).tolist(), "AB_x": ((A @ B) @ x).tolist(),
                  "AB": (A @ B).tolist(), "BA": (B @ A).tolist()}
print("A(Bx) =", A @ (B @ x), " (AB)x =", (A @ B) @ x, " but BA != AB:", (B @ A).tolist(), (A @ B).tolist())

# 2. GPT-2 layer 0 attention heads
m = GPT2Model.from_pretrained("openai-community/gpt2").eval()
blk = m.h[0]
W = blk.attn.c_attn.weight.detach().numpy().astype(np.float64)          # (768, 2304): x @ W -> [q | k | v]
Wq, Wk = W[:, :768], W[:, 768:1536]
with torch.no_grad():
    E = blk.ln_1(m.wte.weight).numpy().astype(np.float64)              # what layer 0 attention reads (no positions)
Ec = E - E.mean(0)
total = (Ec ** 2).sum()
rng = np.random.default_rng(0)
heads = []
for h in range(12):
    q, k = Wq[:, 64 * h:64 * (h + 1)], Wk[:, 64 * h:64 * (h + 1)]
    QK = q @ k.T                                                        # 768 x 768
    s = np.linalg.svd(QK, compute_uv=False)
    rank = int((s > s[0] * 768 * np.finfo(np.float32).eps).sum())
    basis, _ = np.linalg.qr(k)                                          # the 64 directions the keys read
    seen = float(((Ec @ basis) ** 2).sum() / total)
    rnd, _ = np.linalg.qr(rng.standard_normal((768, 64)))
    seen_rand = float(((Ec @ rnd) ** 2).sum() / total)
    heads.append({"head": h, "rank": rank, "share_seen": round(seen, 4), "share_seen_random": round(seen_rand, 4),
                  "top_singular_share": round(float(s[0] ** 2 / (s ** 2).sum()), 4)})
    print(f"head {h:2d}: rank {rank}, key directions hold {seen * 100:5.1f}% of the embeddings' variation "
          f"(random 64 directions: {seen_rand * 100:4.1f}%)")
res["heads"] = heads
res["mean_share_seen"] = round(float(np.mean([h["share_seen"] for h in heads])), 4)
res["min_max_share_seen"] = [min(h["share_seen"] for h in heads), max(h["share_seen"] for h in heads)]
print("average share seen:", res["mean_share_seen"], "range", res["min_max_share_seen"])
s_all = np.linalg.svd(Wk, compute_uv=False)                            # all 12 heads' key directions together
res["all_heads_rank"] = int((s_all > s_all[0] * 768 * np.finfo(np.float32).eps).sum())
res["all_heads_smallest_over_largest"] = float(s_all[-1] / s_all[0])
print("all 12 heads together: rank", res["all_heads_rank"], "of 768; smallest/largest singular value",
      f"{res['all_heads_smallest_over_largest']:.1e}")
json.dump(res, open("results.json", "w"), indent=1)
