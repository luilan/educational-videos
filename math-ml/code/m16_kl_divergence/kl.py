"""KL divergence: the gap between cross-entropy and entropy; not a distance; how LLMs use it.

    pip install -r requirements.txt
    python kl.py             # writes results.json (~10 minutes on a CPU)

1. By hand: p = (0.5, 0.5), q = (0.9, 0.1). KL(p||q) and KL(q||p) differ. Cross-entropy = entropy + KL.
2. Fit one Gaussian q to a two-peaked p (equal mixture of N(-2, 0.5^2) and N(2, 0.5^2)) by minimising
   forward KL(p||q) (covers both peaks) and reverse KL(q||p) (picks one), on a grid.
3. GPT-2 small vs a copy fine-tuned on Shakespeare (full fine-tune, 150 steps of 8 x 128 tokens, as in episode 4):
   KL between their next-token distributions, token by token, on held-out Shakespeare and on modern English
   (modern_text.txt: the narration of this course's episodes 1-15); both directions; the tokens with the largest KL.
"""
import json

import numpy as np
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
torch.manual_seed(0)
res = {}

# 1. by hand
p = np.array([0.5, 0.5]); q = np.array([0.9, 0.1])
kl = lambda a, b: float((a * np.log2(a / b)).sum())
H = lambda a: float(-(a * np.log2(a)).sum())
CE = lambda a, b: float(-(a * np.log2(b)).sum())
res["hand"] = {"kl_pq": kl(p, q), "kl_qp": kl(q, p), "H_p": H(p), "CE_pq": CE(p, q)}
print(f"p = (0.5, 0.5), q = (0.9, 0.1): KL(p||q) = {kl(p, q):.4f} bits, KL(q||p) = {kl(q, p):.4f} bits; "
      f"H(p) = {H(p)} + KL = {H(p) + kl(p, q):.4f} = cross-entropy {CE(p, q):.4f}")

# 2. forward vs reverse KL fit
x = np.linspace(-8, 8, 4001); dx = x[1] - x[0]
g = lambda m, s: np.exp(-(x - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
P = 0.5 * g(-2, 0.5) + 0.5 * g(2, 0.5)
eps = 1e-300
best_f, best_r = (None, np.inf), (None, np.inf)
for m in np.linspace(-3, 3, 241):
    for s in np.linspace(0.2, 3.0, 141):
        Q = g(m, s)
        f = float((P * (np.log(P + eps) - np.log(Q + eps))).sum() * dx)
        r = float((Q * (np.log(Q + eps) - np.log(P + eps))).sum() * dx)
        if f < best_f[1]:
            best_f = ((m, s), f)
        if r < best_r[1]:
            best_r = ((m, s), r)
res["fit"] = {"x": x[::20].tolist(), "p": P[::20].tolist(),
              "forward": {"mean": best_f[0][0], "std": best_f[0][1], "kl": best_f[1], "q": g(*best_f[0])[::20].tolist()},
              "reverse": {"mean": best_r[0][0], "std": best_r[0][1], "kl": best_r[1], "q": g(*best_r[0])[::20].tolist()},
              "moment_std": float(np.sqrt(4 + 0.25))}
print(f"two peaks at -2 and 2 (std 0.5): forward KL(p||q) fit mean {best_f[0][0]:.2f} std {best_f[0][1]:.2f} (moments: 0, {np.sqrt(4.25):.2f}); "
      f"reverse KL(q||p) fit mean {best_r[0][0]:.2f} std {best_r[0][1]:.2f}")

# 3. GPT-2 vs fine-tuned
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
base = GPT2LMHeadModel.from_pretrained("openai-community/gpt2").eval()
ft = GPT2LMHeadModel.from_pretrained("openai-community/gpt2")
ids = torch.tensor(tok(open("tiny_shakespeare.txt").read()).input_ids)
cut = int(0.9 * len(ids)); train, held = ids[:cut], ids[cut:]
opt = torch.optim.AdamW(ft.parameters(), lr=1e-4, weight_decay=0.0)
gen = torch.Generator().manual_seed(1)
ft.train()
for step in range(150):
    st = torch.randint(0, len(train) - 129, (8,), generator=gen)
    xb = torch.stack([train[s:s + 128] for s in st])
    loss = ft(xb, labels=xb).loss
    opt.zero_grad(); loss.backward(); opt.step()
ft.eval()


def per_token(text_ids, n=1024):
    x = text_ids[:n][None]
    with torch.no_grad():
        lb = torch.log_softmax(base(x).logits[0, :-1], -1)
        lf = torch.log_softmax(ft(x).logits[0, :-1], -1)
    kl_fb = (lf.exp() * (lf - lb)).sum(-1) / np.log(2)       # KL(fine-tuned || base), bits
    kl_bf = (lb.exp() * (lb - lf)).sum(-1) / np.log(2)
    nxt = x[0, 1:]
    lossb = float(-lb[torch.arange(len(nxt)), nxt].mean()); lossf = float(-lf[torch.arange(len(nxt)), nxt].mean())
    return kl_fb, kl_bf, lossb, lossf, x[0]


modern = torch.tensor(tok(open("modern_text.txt").read()).input_ids)
out = {}
for name, t in (("shakespeare", held), ("modern", modern)):
    a, b, lb_, lf_, xx = per_token(t)
    top = torch.argsort(a, descending=True)[:8]
    out[name] = {"tokens": int(len(a)), "kl_ft_base_mean": float(a.mean()), "kl_base_ft_mean": float(b.mean()),
                 "kl_ft_base_median": float(a.median()), "loss_base_nats": lb_, "loss_ft_nats": lf_,
                 "top": [{"context": tok.decode(xx[max(0, int(i) - 6):int(i) + 1]), "next": tok.decode(xx[int(i) + 1:int(i) + 2]),
                          "kl": float(a[i])} for i in top],
                 "kl_values": a.tolist()}
    print(f"{name}: {len(a)} tokens; mean KL(fine-tuned||base) {a.mean():.3f} bits, KL(base||fine-tuned) {b.mean():.3f} bits; "
          f"median {a.median():.3f}; loss base {lb_:.3f} -> fine-tuned {lf_:.3f} nats")
    for e in out[name]["top"][:5]:
        print(f"   {e['kl']:.2f} bits after {e['context']!r}")
res["gpt2"] = out
json.dump(res, open("results.json", "w"), indent=1)
