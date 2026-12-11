"""Momentum and Adam: averaging gradients, and scaling each parameter's step.

    pip install -r requirements.txt
    python opt.py            # writes results.json (a few minutes on a CPU)

1. Bowl with curvatures 1 and 1/kappa (kappa = 100): plain gradient descent (best fixed step) vs heavy-ball momentum
   (best step and beta) vs momentum with the common beta = 0.9; steps to cut the loss a million-fold, and the paths.
2. Adam on the same bowl: per-parameter scaling makes the two directions move at the same speed.
3. Adam by hand (m, v, bias correction) vs torch.optim.Adam on a small network: identical after 200 steps. And the
   first step: with bias correction every parameter moves by about lr.
4. A small real task: a character-level model (one hidden layer, previous 3 characters -> next) on Tiny Shakespeare,
   300 full-batch steps with SGD, momentum and Adam, each at its best learning rate from a small sweep.
"""
import json

import numpy as np
import torch

torch.set_num_threads(8)
res = {}

# 1-2. bowl
def bowl_run(kappa, method, lr, beta=0.0, steps=20000, start=(1.0, 1.0), keep=0, b1=0.9, b2=0.999, eps=1e-8):
    lam = np.array([1.0, 1.0 / kappa])
    p = np.array(start, float)
    f0 = 0.5 * (lam * p ** 2).sum()
    v = np.zeros(2); m = np.zeros(2); s = np.zeros(2)
    path = [p.tolist()]
    for k in range(1, steps + 1):
        g = lam * p
        if method == "gd":
            p = p - lr * g
        elif method == "momentum":
            v = beta * v + g
            p = p - lr * v
        elif method == "adam":
            m = b1 * m + (1 - b1) * g
            s = b2 * s + (1 - b2) * g * g
            mh, sh = m / (1 - b1 ** k), s / (1 - b2 ** k)
            p = p - lr * mh / (np.sqrt(sh) + eps)
        if k <= keep:
            path.append(p.tolist())
        f = 0.5 * (lam * p ** 2).sum()
        if not np.isfinite(f) or f > 1e12:
            return None, path
        if f <= 1e-6 * f0:
            return k, path
    return None, path


kappa = 100
lmax, lmin = 1.0, 1.0 / kappa
gd_lr = 2 / (lmax + lmin)
hb_lr = 4 / (np.sqrt(lmax) + np.sqrt(lmin)) ** 2
hb_beta = ((np.sqrt(kappa) - 1) / (np.sqrt(kappa) + 1)) ** 2
k_gd, p_gd = bowl_run(kappa, "gd", gd_lr, keep=60, start=(1.0, 10.0))
k_hb, p_hb = bowl_run(kappa, "momentum", hb_lr, hb_beta, keep=60, start=(1.0, 10.0))
k_09, p_09 = bowl_run(kappa, "momentum", 0.1, 0.9, keep=60, start=(1.0, 10.0))
adam_rows = []
for lr in (0.3, 0.1, 0.03):
    k_ad, p_ad = bowl_run(kappa, "adam", lr, keep=60, start=(1.0, 10.0), steps=20000)
    adam_rows.append({"lr": lr, "steps": k_ad})
_, p_ad = bowl_run(kappa, "adam", 0.3, keep=60, start=(1.0, 10.0))
res["bowl"] = {"kappa": kappa, "gd": {"lr": gd_lr, "steps": k_gd, "path": p_gd},
               "heavy_ball": {"lr": hb_lr, "beta": hb_beta, "steps": k_hb, "path": p_hb},
               "momentum_0.9": {"lr": 0.1, "beta": 0.9, "steps": k_09, "path": p_09},
               "adam": {"rows": adam_rows, "path_lr0.3": p_ad}}
print(f"bowl kappa {kappa}, start (1, 10): GD (lr {gd_lr:.3f}) {k_gd} steps; heavy ball (lr {hb_lr:.3f}, beta {hb_beta:.3f}) "
      f"{k_hb} steps; momentum beta 0.9 lr 0.1: {k_09} steps; Adam: " + ", ".join(f"lr {r['lr']}: {r['steps']}" for r in adam_rows))

# 3. Adam by hand vs torch
torch.manual_seed(0)
net = torch.nn.Sequential(torch.nn.Linear(10, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1))
X = torch.randn(256, 10); y = torch.randn(256, 1)
net2 = torch.nn.Sequential(torch.nn.Linear(10, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1))
net2.load_state_dict(net.state_dict())
opt = torch.optim.Adam(net.parameters(), lr=1e-2)
lr, b1, b2, eps = 1e-2, 0.9, 0.999, 1e-8
M = [torch.zeros_like(p) for p in net2.parameters()]
V = [torch.zeros_like(p) for p in net2.parameters()]
first_step = None
for t in range(1, 201):
    opt.zero_grad(); ((net(X) - y) ** 2).mean().backward(); opt.step()
    net2.zero_grad(); ((net2(X) - y) ** 2).mean().backward()
    with torch.no_grad():
        moves = []
        for p, m, v in zip(net2.parameters(), M, V):
            m.mul_(b1).add_((1 - b1) * p.grad)
            v.mul_(b2).add_((1 - b2) * p.grad ** 2)
            mh, vh = m / (1 - b1 ** t), v / (1 - b2 ** t)
            step = lr * mh / (vh.sqrt() + eps)
            p -= step
            moves.append(step.abs().flatten())
        if t == 1:
            mv = torch.cat(moves)
            first_step = {"median": float(mv.median()), "min": float(mv.min()), "max": float(mv.max())}
diff = max(float((a - b).abs().max()) for a, b in zip(net.parameters(), net2.parameters()))
# without bias correction the first step is off: m = 0.1 g, v = 0.001 g^2 -> 0.1/sqrt(0.001) = 3.16 x lr
res["adam_check"] = {"max_param_diff_after_200": diff, "first_step": first_step, "lr": lr,
                     "no_correction_first_step_factor": 0.1 / np.sqrt(0.001)}
print(f"Adam by hand vs torch after 200 steps: max parameter difference {diff:.1e}; first step sizes: median {first_step['median']:.5f}, "
      f"range {first_step['min']:.5f}-{first_step['max']:.5f} (lr {lr}); without bias correction the first step would be "
      f"{0.1 / np.sqrt(0.001):.2f} x lr")

# 4. char model on Tiny Shakespeare
text = open("tiny_shakespeare.txt").read()
chars = sorted(set(text)); idx = {c: i for i, c in enumerate(chars)}
data = torch.tensor([idx[c] for c in text[:200000]])
ctx = 3
Xc = torch.stack([data[i:len(data) - ctx + i] for i in range(ctx)], 1)
Yc = data[ctx:]
held = torch.tensor([idx[c] for c in text[-20000:]])
Xh = torch.stack([held[i:len(held) - ctx + i] for i in range(ctx)], 1); Yh = held[ctx:]
V_ = len(chars)


def make():
    torch.manual_seed(1)
    return torch.nn.Sequential(torch.nn.Embedding(V_, 16), torch.nn.Flatten(), torch.nn.Linear(16 * ctx, 128), torch.nn.Tanh(),
                               torch.nn.Linear(128, V_))


def train(name, lr, steps=300):
    model = make()
    if name == "sgd":
        o = torch.optim.SGD(model.parameters(), lr=lr)
    elif name == "momentum":
        o = torch.optim.SGD(model.parameters(), lr=lr, momentum=0.9)
    else:
        o = torch.optim.Adam(model.parameters(), lr=lr)
    curve = []
    for s in range(steps):
        loss = torch.nn.functional.cross_entropy(model(Xc), Yc)
        o.zero_grad(); loss.backward(); o.step()
        if s % 10 == 0:
            curve.append(float(loss))
        if not np.isfinite(float(loss)):
            return float("inf"), curve
    with torch.no_grad():
        h = float(torch.nn.functional.cross_entropy(model(Xh), Yh))
    return h, curve


grid = {"sgd": [0.3, 1.0, 3.0, 10.0], "momentum": [0.03, 0.1, 0.3, 1.0], "adam": [0.001, 0.003, 0.01, 0.03]}
real = {}
for name, lrs in grid.items():
    best = None
    rows = []
    for lr in lrs:
        h, curve = train(name, lr)
        rows.append({"lr": lr, "held": h})
        if best is None or h < best["held"]:
            best = {"lr": lr, "held": h, "curve": curve}
    real[name] = {"rows": rows, "best": best}
    print(f"{name:8s}: " + ", ".join(f"lr {r['lr']}: {r['held']:.3f}" for r in rows) + f"  -> best {best['held']:.3f} at lr {best['lr']}")
res["chars"] = {"vocab": V_, "context": ctx, "train_examples": int(len(Yc)), "uniform_loss": float(np.log(V_)), "optimizers": real}
json.dump(res, open("results.json", "w"), indent=1)
