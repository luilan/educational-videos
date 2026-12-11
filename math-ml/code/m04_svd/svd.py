"""The SVD: every matrix is rotate, stretch, rotate; the best rank-k approximation keeps the top k singular values.

    pip install -r requirements.txt
    python svd.py            # writes results.json (a few minutes on a CPU)

1. By hand: M = [[3, 0], [4, 5]] = U S V^T; the unit circle becomes an ellipse with half-axes sigma_1, sigma_2.
2. GPT-2 small, layer 5 MLP input weight (768 x 3072): singular values; error of the rank-k truncation vs the
   Eckart-Young formula sqrt(sum of the dropped sigma^2), and vs keeping k random directions.
3. Compress every MLP weight in GPT-2 (24 matrices) to rank k: loss on eval_text.txt (Shakespeare, ~3k tokens).
4. Fine-tuning changes are low rank: Qwen2.5-0.5B-Instruct minus Qwen2.5-0.5B, for several weight matrices: share of
   the change's squared size in its top 8 / 64 singular directions, vs the same share for the weight itself.
"""
import json
import os

import numpy as np
import torch
from huggingface_hub import hf_hub_download
from safetensors import safe_open
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
res = {}
rng = np.random.default_rng(0)

# 1. by hand
M = np.array([[3.0, 0.0], [4.0, 5.0]])
U, S, Vt = np.linalg.svd(M)
res["hand"] = {"M": M.tolist(), "U": U.tolist(), "S": S.tolist(), "Vt": Vt.tolist(),
               "U_deg": float(np.degrees(np.arctan2(U[1, 0], U[0, 0]))), "V_deg": float(np.degrees(np.arctan2(Vt[0, 1], Vt[0, 0])))}
print("M = U S V^T: singular values", S.round(4), " U", U.round(4).tolist(), " V^T", Vt.round(4).tolist())

# 2. one GPT-2 matrix
model = GPT2LMHeadModel.from_pretrained("openai-community/gpt2").eval()
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
W = model.transformer.h[5].mlp.c_fc.weight.detach().numpy().astype(np.float64)     # 768 x 3072
U, S, Vt = np.linalg.svd(W, full_matrices=False)
tot = np.sqrt((S ** 2).sum())
ks = [8, 32, 64, 128, 256, 384, 512, 768]
one = []
for k in ks:
    Wk = (U[:, :k] * S[:k]) @ Vt[:k]
    err = np.linalg.norm(W - Wk) / tot
    ey = np.sqrt((S[k:] ** 2).sum()) / tot
    Q, _ = np.linalg.qr(rng.standard_normal((768, k)))
    rerr = np.linalg.norm(W - Q @ (Q.T @ W)) / tot
    one.append({"k": k, "svd_err": float(err), "eckart_young": float(ey), "random_err": float(rerr),
                "params_share": k * (768 + 3072) / (768 * 3072)})
    print(f"rank {k:3d}: SVD error {err:.4f} (formula {ey:.4f}), random {k} directions {rerr:.4f}, params {one[-1]['params_share']:.2f}")
res["one_matrix"] = {"name": "h.5.mlp.c_fc (768x3072)", "sigma": S.tolist(), "rows": one}

# 3. compress all MLP weights, measure loss
ids = tok(open("eval_text.txt").read(), return_tensors="pt").input_ids[0]
chunks = [ids[i:i + 512] for i in range(0, len(ids) - 1, 512)]


def loss():
    tot_l, n = 0.0, 0
    with torch.no_grad():
        for c in chunks:
            if len(c) < 2:
                continue
            out = model(c[None], labels=c[None])
            tot_l += out.loss.item() * (len(c) - 1)
            n += len(c) - 1
    return tot_l / n


orig = {}
svds = {}
for i, blk in enumerate(model.transformer.h):
    for name in ("c_fc", "c_proj"):
        w = getattr(blk.mlp, name).weight.data
        orig[(i, name)] = w.clone()
        svds[(i, name)] = torch.linalg.svd(w.double(), full_matrices=False)
base = loss()
print(f"tokens {len(ids)}; full model loss {base:.4f} (perplexity {np.exp(base):.1f})")
rows = []
for k in [32, 64, 128, 256, 384, 512, 640]:
    for key, (u, s, vt) in svds.items():
        i, name = key
        getattr(model.transformer.h[i].mlp, name).weight.data = ((u[:, :k] * s[:k]) @ vt[:k]).float()
    l = loss()
    rows.append({"k": k, "loss": l, "ppl": float(np.exp(l)), "params_share": k * (768 + 3072) / (768 * 3072)})
    print(f"all MLP weights at rank {k:3d} ({rows[-1]['params_share']:.2f} of the parameters): loss {l:.4f}  ppl {np.exp(l):.1f}")
for key, w in orig.items():
    i, name = key
    getattr(model.transformer.h[i].mlp, name).weight.data = w
res["compress"] = {"tokens": int(len(ids)), "base_loss": base, "base_ppl": float(np.exp(base)), "rows": rows}

# 4. Qwen base vs instruct
pb = hf_hub_download("Qwen/Qwen2.5-0.5B", "model.safetensors")
pi = hf_hub_download("Qwen/Qwen2.5-0.5B-Instruct", "model.safetensors")
names = [f"model.layers.{l}.{m}.weight" for l in (4, 12, 20) for m in ("self_attn.q_proj", "mlp.up_proj")]
qrows = []
with safe_open(pb, "pt") as fb, safe_open(pi, "pt") as fi:
    for n in names:
        Wb = fb.get_tensor(n).double()
        Wi = fi.get_tensor(n).double()
        D = Wi - Wb
        sd = torch.linalg.svdvals(D)
        sw = torch.linalg.svdvals(Wb)
        e = lambda s, k: float((s[:k] ** 2).sum() / (s ** 2).sum())
        r = {"name": n, "shape": list(Wb.shape), "rel_change": float(D.norm() / Wb.norm()),
             "delta_top8": e(sd, 8), "delta_top64": e(sd, 64), "weight_top8": e(sw, 8), "weight_top64": e(sw, 64)}
        qrows.append(r)
        print(f"{n:38s} {tuple(Wb.shape)} change {r['rel_change']:.4f} of the weight; top 8 / 64 directions hold "
              f"{r['delta_top8']:.3f} / {r['delta_top64']:.3f} of the change vs {r['weight_top8']:.3f} / {r['weight_top64']:.3f} of the weight")
res["qwen_delta"] = qrows
for k in ("delta_top8", "delta_top64", "weight_top8", "weight_top64"):
    res[f"mean_{k}"] = float(np.mean([r[k] for r in qrows]))
print({k: round(v, 3) for k, v in res.items() if k.startswith("mean_")})
json.dump(res, open("results.json", "w"), indent=1)
