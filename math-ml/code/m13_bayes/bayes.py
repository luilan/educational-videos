"""Bayes' rule: prior x likelihood -> posterior; MAP estimates; a Gaussian prior is weight decay.

    pip install -r requirements.txt
    python bayes.py          # writes results.json (about a minute on a CPU)

1. A coin: 3 heads in 3 throws. Maximum likelihood says p = 1. With a Beta(2, 2) prior ("probably fair-ish") the
   posterior is Beta(5, 2): MAP 0.8, mean 0.714.
2. Character bigrams of Tiny Shakespeare: a Dirichlet(alpha) prior gives add-alpha smoothing (posterior mean). Held-out
   loss for several alpha.
3. Least squares with a Gaussian prior on the weights: the MAP solution is ridge regression, (X^T X + lambda I)^-1 X^T y,
   and gradient descent with weight decay lambda converges to the same weights. Task: predict a GPT-2 token's length in
   characters from its embedding, trained on only 1,000 tokens, tested on 10,000 others, for several lambda.
"""
import json

import numpy as np
from transformers import GPT2Model, GPT2TokenizerFast

res = {}

# 1. coin
h, t = 3, 0
a, b = 2, 2
p = np.linspace(0.001, 0.999, 999)
from math import gamma
beta_pdf = lambda x, a_, b_: gamma(a_ + b_) / (gamma(a_) * gamma(b_)) * x ** (a_ - 1) * (1 - x) ** (b_ - 1)
prior = beta_pdf(p, a, b)
lik = p ** h * (1 - p) ** t
post = beta_pdf(p, a + h, b + t)
res["coin"] = {"heads": h, "tails": t, "prior": [a, b], "posterior": [a + h, b + t], "ml": h / (h + t),
               "map": (a + h - 1) / (a + b + h + t - 2), "post_mean": (a + h) / (a + b + h + t),
               "p": p[::10].tolist(), "prior_pdf": prior[::10].tolist(), "lik": (lik / lik.max())[::10].tolist(),
               "post_pdf": post[::10].tolist()}
print(f"coin {h}/{h + t}: ML {h / (h + t):.3f}; prior Beta({a},{b}) -> posterior Beta({a + h},{b + t}): MAP {res['coin']['map']:.3f}, mean {res['coin']['post_mean']:.3f}")

# 2. bigram smoothing = Dirichlet prior
text = open("tiny_shakespeare.txt").read()
chars = sorted(set(text)); V = len(chars); idx = {c: i for i, c in enumerate(chars)}
d = np.array([idx[c] for c in text]); cut = int(0.9 * len(d)); tr, ho = d[:cut], d[cut:]
C = np.zeros((V, V)); np.add.at(C, (tr[:-1], tr[1:]), 1)
rows = []
for alpha in (0.001, 0.01, 0.1, 0.5, 1.0, 2.0, 5.0):
    P = (C + alpha) / (C + alpha).sum(1, keepdims=True)
    rows.append({"alpha": alpha, "held": float(-np.log(P[ho[:-1], ho[1:]]).mean()), "train": float(-np.log(P[tr[:-1], tr[1:]]).mean())})
    print(f"bigram, add-{alpha}: held-out {rows[-1]['held']:.4f}, training {rows[-1]['train']:.4f}")
res["bigram"] = rows

# 3. ridge = MAP = weight decay
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
E = GPT2Model.from_pretrained("openai-community/gpt2").wte.weight.detach().numpy().astype(np.float64)
y = np.array([len(tok.decode([i])) for i in range(len(E))], dtype=np.float64)
rng = np.random.default_rng(0)
perm = rng.permutation(len(E))
tri, tei = perm[:1000], perm[1000:11000]
X = E[tri]; Xt = E[tei]
mu, ym = X.mean(0), y[tri].mean()
Xc, Xtc = X - mu, Xt - mu
yc = y[tri] - ym
n = len(Xc)
mse = lambda w, A, yy: float(((A @ w + ym - yy) ** 2).mean())
ridge = []
for lam in (0.0, 1e-4, 1e-3, 1e-2, 3e-2, 1e-1, 1.0):
    w = np.linalg.lstsq(Xc.T @ Xc / n + lam * np.eye(768), Xc.T @ yc / n, rcond=None)[0]
    ridge.append({"lambda": lam, "train_mse": mse(w, Xc, y[tri]), "test_mse": mse(w, Xtc, y[tei]), "w_norm": float(np.linalg.norm(w))})
    print(f"lambda {lam:g}: train MSE {ridge[-1]['train_mse']:.3f}, test MSE {ridge[-1]['test_mse']:.3f}, |w| {ridge[-1]['w_norm']:.1f}")
base = float(((ym - y[tei]) ** 2).mean())
# gradient descent with weight decay converges to the ridge solution
lam = 1e-2
H = Xc.T @ Xc / n + lam * np.eye(768)
lr = 1.9 / np.linalg.eigvalsh(H)[-1]
w = np.zeros(768)
for step in range(20000):
    w -= lr * (Xc.T @ (Xc @ w - yc) / n + lam * w)
w_r = np.linalg.solve(H, Xc.T @ yc / n)
res["ridge"] = {"rows": ridge, "train_n": 1000, "test_n": 10000, "predict_mean_mse": base,
                "gd_vs_closed_form": float(np.abs(w - w_r).max()), "gd_lambda": lam, "gd_steps": 20000}
print(f"predicting the mean: test MSE {base:.3f}; gradient descent with weight decay {lam} vs ridge closed form: max weight difference {res['ridge']['gd_vs_closed_form']:.1e}")
json.dump(res, open("results.json", "w"), indent=1)
