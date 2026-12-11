"""Gradient descent, properly: the step size and the curvature decide speed and stability.

    pip install -r requirements.txt
    python gd.py             # writes results.json (about a minute on a CPU)

1. One dimension: f(x) = (lambda/2) x^2 with lambda = 1. Each step multiplies x by (1 - lr * lambda): lr 0.5, 1, 1.9, 2.1.
2. Bowls f = (1/2)(x^2 + y^2 / kappa) with condition number kappa = 1, 10, 100: steps to shrink the loss a
   million-fold with the best fixed step 2 / (lambda_max + lambda_min), and the path for kappa = 10.
3. Step-size sweep on the kappa = 10 bowl: steps to converge vs lr; divergence above 2 / lambda_max.
4. A real problem: predict each token's length in characters from its GPT-2 embedding with least squares, trained by
   full-batch gradient descent. The Hessian is X^T X / n: its top eigenvalue sets the largest stable step, its
   condition number the speed.
"""
import json

import numpy as np
from transformers import GPT2Model, GPT2TokenizerFast

res = {}

# 1. one dimension
one = {}
for lr in (0.5, 1.0, 1.9, 2.1):
    x, xs = 1.0, [1.0]
    for _ in range(10):
        x = x - lr * x
        xs.append(x)
    one[str(lr)] = xs
    print(f"lr {lr}: x = " + ", ".join(f"{v:.3g}" for v in xs[:7]))
res["one_d"] = one

# 2. bowls
def run(kappa, lr, steps=100000, start=(1.0, 1.0), keep=0):
    lam = np.array([1.0, 1.0 / kappa])
    p = np.array(start, float)
    f0 = 0.5 * (lam * p ** 2).sum()
    path = [p.tolist()]
    for k in range(1, steps + 1):
        p = p - lr * lam * p
        if k <= keep:
            path.append(p.tolist())
        f = 0.5 * (lam * p ** 2).sum()
        if not np.isfinite(f) or f > 1e12 * f0:
            return None, path
        if f <= 1e-6 * f0:
            return k, path
    return None, path


bowls = {}
for kappa in (1, 10, 100):
    lr = 2 / (1 + 1 / kappa)
    k, _ = run(kappa, lr)
    k1, _ = run(kappa, 1.0)
    bowls[str(kappa)] = {"best_lr": lr, "steps_best": k, "steps_lr1": k1, "rate": (kappa - 1) / (kappa + 1)}
    print(f"kappa {kappa:3d}: best lr {lr:.3f} -> {k} steps (rate {(kappa - 1) / (kappa + 1):.3f} per step); lr 1 -> {k1} steps")
res["bowls"] = bowls
_, path10 = run(10, 2 / 1.1, steps=12, start=(1.0, 3.0), keep=12)
_, path10s = run(10, 1.9, steps=12, start=(1.0, 3.0), keep=12)
res["path_kappa10"] = {"best": path10, "lr1.9": path10s}

# 3. sweep on kappa = 10
sweep = []
for lr in np.round(np.arange(0.1, 2.21, 0.1), 2):
    k, _ = run(10, float(lr))
    sweep.append({"lr": float(lr), "steps": k})
res["sweep_kappa10"] = sweep
print("kappa 10 sweep:", ", ".join(f"{s['lr']}: {s['steps']}" for s in sweep))

# 4. real least squares
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
E = GPT2Model.from_pretrained("openai-community/gpt2").wte.weight.detach().numpy().astype(np.float64)
y = np.array([len(tok.decode([i])) for i in range(len(E))], dtype=np.float64)
X = np.hstack([E, np.ones((len(E), 1))])
n = len(X)
H = X.T @ X / n
ev = np.linalg.eigvalsh(H)
lmax, lmin = float(ev[-1]), float(ev[0])
w_star = np.linalg.lstsq(X, y, rcond=None)[0]
loss = lambda w: float(((X @ w - y) ** 2).mean() / 2)
L_star, L0 = loss(w_star), loss(np.zeros(X.shape[1]))
print(f"least squares on {n} tokens x {X.shape[1]} features: lambda_max {lmax:.4f}, lambda_min {lmin:.2e}, condition "
      f"{lmax / lmin:.3g}; 2/lambda_max = {2 / lmax:.4f}; loss at 0: {L0:.3f}, best: {L_star:.4f} (mean length {y.mean():.2f})")
real = {"n": n, "d": X.shape[1], "lmax": lmax, "lmin": lmin, "cond": lmax / lmin, "lr_max": 2 / lmax, "L0": L0, "L_star": L_star,
        "runs": {}}
for frac in (0.5, 0.99, 1.01):
    lr = frac * 2 / lmax
    w = np.zeros(X.shape[1])
    hist = []
    for step in range(1, 1001):
        w -= lr * (X.T @ (X @ w - y) / n)
        if step in (1, 10, 100, 1000) or step % 50 == 0:
            hist.append((step, loss(w)))
        if not np.isfinite(loss(w)) or loss(w) > 1e6:
            break
    real["runs"][str(frac)] = hist
    print(f"lr = {frac} x 2/lambda_max: loss after " + ", ".join(f"{s}: {l:.4g}" for s, l in hist if s in (1, 10, 100, 1000))
          + (f" (stopped at step {hist[-1][0]}, loss {hist[-1][1]:.3g})" if hist[-1][0] < 1000 else ""))
res["real"] = real
json.dump(res, open("results.json", "w"), indent=1)
