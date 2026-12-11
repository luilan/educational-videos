"""PCA: the directions of largest variance = eigenvectors of the covariance = SVD of the centred data.

    pip install -r requirements.txt
    python pca.py            # writes results.json (about a minute on a CPU)

1. By hand: a stretched 2-D cloud of 200 points; covariance, its top eigenvector and the variance shares.
2. GPT-2 small's token embeddings: eigenvalues of the covariance equal squared singular values / n of the centred data.
3. A 2-D map of 40 words from four groups (numbers, colours, days/months, countries): PCA of their embeddings.
4. Activations: the residual stream after layer 6 on Shakespeare (eval_text.txt). How much variance the top directions
   hold, with and without the first position of each window, and which tokens sit at the ends of PC1.
"""
import json

import numpy as np
import torch
from transformers import GPT2Model, GPT2TokenizerFast

torch.set_num_threads(4)
rng = np.random.default_rng(0)
res = {}

# 1. by hand
X = rng.standard_normal((200, 2)) @ np.array([[2.0, 0.0], [0.0, 0.6]])
th = np.radians(30)
X = X @ np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]])
Xc = X - X.mean(0)
C = Xc.T @ Xc / len(Xc)
w, V = np.linalg.eigh(C)
w, V = w[::-1], V[:, ::-1]
v1 = V[:, 0] * np.sign(V[0, 0])
res["hand"] = {"points": X.round(3).tolist(), "cov": C.tolist(), "eigenvalues": w.tolist(), "pc1": v1.tolist(),
               "pc1_deg": float(np.degrees(np.arctan2(v1[1], v1[0]))), "share": (w / w.sum()).tolist()}
print(f"2-D cloud: covariance {C.round(3).tolist()}, eigenvalues {w.round(3)}, PC1 at {res['hand']['pc1_deg']:.1f}°,"
      f" shares {(w / w.sum()).round(3)}")

# 2. GPT-2 embeddings: eigh(cov) == svd(centred)^2 / n
m = GPT2Model.from_pretrained("openai-community/gpt2").eval()
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
E = m.wte.weight.detach().numpy().astype(np.float64)
Ec = E - E.mean(0)
ev = np.linalg.eigh(Ec.T @ Ec / len(Ec))[0][::-1]
sv = np.linalg.svd(Ec, compute_uv=False)
res["gpt2_emb"] = {"eig_top3": ev[:3].tolist(), "svd2_over_n_top3": (sv[:3] ** 2 / len(Ec)).tolist(),
                   "max_abs_diff": float(np.abs(ev - sv ** 2 / len(Ec)).max()), "share_top2": float(ev[:2].sum() / ev.sum())}
print("embeddings: eigenvalues", ev[:3].round(5), " sigma^2/n", (sv[:3] ** 2 / len(Ec)).round(5),
      f" max difference {res['gpt2_emb']['max_abs_diff']:.2e}; top 2 directions hold {res['gpt2_emb']['share_top2']:.3f}")

# 3. 40 words in 2-D
groups = {"numbers": " one two three four five six seven eight nine ten",
          "colours": " red blue green yellow black white purple orange brown pink",
          "time": " Monday Tuesday Friday Sunday January March June August October December",
          "countries": " France Germany Spain Italy Japan China Brazil Canada Mexico Russia"}
words, vecs, labels = [], [], []
for gname, ws in groups.items():
    for wd in ws.split():
        t = tok(" " + wd).input_ids
        assert len(t) == 1, wd
        words.append(wd); labels.append(gname); vecs.append(E[t[0]])
Vw = np.array(vecs)
Vwc = Vw - Vw.mean(0)
U, S, Vt = np.linalg.svd(Vwc, full_matrices=False)
P = Vwc @ Vt[:2].T
share2 = float((S[:2] ** 2).sum() / (S ** 2).sum())
# how well do the 2 coordinates separate the groups? nearest-centroid accuracy in 2-D (leave-one-out)
lab = np.array(labels)
ok = 0
for i in range(len(P)):
    cents = {gname: P[(lab == gname) & (np.arange(len(P)) != i)].mean(0) for gname in groups}
    ok += min(cents, key=lambda gname: np.linalg.norm(P[i] - cents[gname])) == lab[i]
res["words"] = {"words": words, "groups": labels, "xy": P.round(4).tolist(), "share_top2": share2, "nearest_centroid_acc": ok / len(P)}
print(f"40 words: top 2 directions hold {share2:.3f} of their variation; nearest-group-centre in 2-D: {ok}/{len(P)} right")

# 4. residual stream after layer 6
ids = tok(open("eval_text.txt").read()).input_ids
W = 256
wins = [ids[i:i + W] for i in range(0, len(ids) - W + 1, W)]
acts, toks, pos = [], [], []
with torch.no_grad():
    for wv in wins:
        h = m(torch.tensor([wv]), output_hidden_states=True).hidden_states[7][0].numpy().astype(np.float64)   # after block 6
        acts.append(h); toks += wv; pos += list(range(len(wv)))
A = np.concatenate(acts)
pos = np.array(pos)


def shares(Z):
    Zc = Z - Z.mean(0)
    s = np.linalg.svd(Zc, compute_uv=False)
    e = s ** 2 / (s ** 2).sum()
    return e, np.linalg.svd(Zc, full_matrices=False)[2][0]


e_all, pc1_all = shares(A)
e_rest, pc1_rest = shares(A[pos > 0])
norms = np.linalg.norm(A, axis=1)
res["acts"] = {"n": int(len(A)), "windows": len(wins), "layer": 6,
               "share_pc1_all": float(e_all[0]), "share_top10_all": float(e_all[:10].sum()),
               "share_pc1_nofirst": float(e_rest[0]), "share_top10_nofirst": float(e_rest[:10].sum()),
               "norm_first_mean": float(norms[pos == 0].mean()), "norm_rest_mean": float(norms[pos > 0].mean()),
               "cum_all": np.cumsum(e_all)[:50].tolist(), "cum_nofirst": np.cumsum(e_rest)[:50].tolist()}
Ar = A[pos > 0]
proj = (Ar - Ar.mean(0)) @ pc1_rest
tr = np.array(toks)[pos > 0]
order = np.argsort(proj)
lo = [tok.decode([t]) for t in tr[order[:12]]]
hi = [tok.decode([t]) for t in tr[order[-12:]][::-1]]
res["acts"]["pc1_low_tokens"] = lo
res["acts"]["pc1_high_tokens"] = hi
print(f"layer-6 activations ({len(A)} tokens): PC1 {e_all[0]:.3f}, top 10 {e_all[:10].sum():.3f}; without position 0: "
      f"PC1 {e_rest[0]:.3f}, top 10 {e_rest[:10].sum():.3f}; mean length first token {norms[pos == 0].mean():.0f} vs rest {norms[pos > 0].mean():.0f}")
print("PC1 low end:", lo)
print("PC1 high end:", hi)
json.dump(res, open("results.json", "w"), indent=1)
