"""Curvature and the Hessian: second derivatives, sharpness, and Hessian-vector products.

    pip install -r requirements.txt
    python hess.py           # writes results.json (a few minutes on a CPU)

1. By hand: f(x, y) = x^2 + 3xy + 5y^2. Hessian [[2, 3], [3, 10]]; its eigenvalues are the curvatures along its
   eigenvectors; the top one is the "sharpness".
2. Hessian-vector products without the Hessian: Hv = gradient of (gradient . v). Checked against the full Hessian of
   a small network (247 parameters).
3. Power iteration on Hessian-vector products: the top Hessian eigenvalue of a character-level model (15,697
   parameters) at initialisation.
4. Sharpness during training: full-batch gradient descent with lr 0.5, 1 and 2 (1000 steps each); the top eigenvalue
   is tracked every 50 steps and compared with 2 / lr, the stability limit from episode 7.
"""
import json

import numpy as np
import torch

torch.set_num_threads(6)
torch.manual_seed(0)
res = {}

# 1. by hand
H = np.array([[2.0, 3.0], [3.0, 10.0]])
w, V = np.linalg.eigh(H)
res["hand"] = {"H": H.tolist(), "eigenvalues": w.tolist(), "top_vec": (V[:, -1] * np.sign(V[0, -1])).tolist()}
print(f"f = x^2 + 3xy + 5y^2: Hessian {H.tolist()}, eigenvalues {w.round(4)}, top direction {res['hand']['top_vec']}")

# 2. HVP vs full Hessian on a small net
Xs = torch.randn(64, 6, dtype=torch.float64); ys = torch.randn(64, 1, dtype=torch.float64)
shapes = [(6, 24), (24,), (24, 3), (3,), (3, 1), (1,)]
nparam = sum(int(np.prod(s)) for s in shapes)


def small_loss(theta):
    parts, i = [], 0
    for s in shapes:
        n = int(np.prod(s)); parts.append(theta[i:i + n].reshape(s)); i += n
    W1, b1, W2, b2, W3, b3 = parts
    h = torch.tanh(torch.tanh(Xs @ W1 + b1) @ W2 + b2)
    return ((h @ W3 + b3 - ys) ** 2).mean()


theta = torch.randn(nparam, dtype=torch.float64) * 0.5
Hfull = torch.autograd.functional.hessian(small_loss, theta)
v = torch.randn(nparam, dtype=torch.float64)


def hvp(lossf, th, vec):
    th = th.detach().requires_grad_(True)
    g = torch.autograd.grad(lossf(th), th, create_graph=True)[0]
    return torch.autograd.grad(g @ vec, th)[0]


diff = float((hvp(small_loss, theta, v) - Hfull @ v).abs().max())
ev = torch.linalg.eigvalsh(Hfull)
res["hvp_check"] = {"params": nparam, "max_diff": diff, "hessian_entries": nparam ** 2, "top_eig": float(ev[-1]),
                    "n_negative": int((ev < -1e-10).sum())}
print(f"small net, {nparam} parameters: HVP vs full Hessian ({nparam ** 2:,} entries) max difference {diff:.1e}; top "
      f"eigenvalue {ev[-1]:.4f}; {int((ev < -1e-10).sum())} negative eigenvalues")

# 3-4. character model
text = open("tiny_shakespeare.txt").read()
chars = sorted(set(text)); idx = {c: i for i, c in enumerate(chars)}
data = torch.tensor([idx[c] for c in text[:20003]])
ctx = 3
Xc = torch.stack([data[i:len(data) - ctx + i] for i in range(ctx)], 1)
Yc = data[ctx:]
Vn = len(chars)


def make():
    torch.manual_seed(1)
    return torch.nn.Sequential(torch.nn.Embedding(Vn, 16), torch.nn.Flatten(), torch.nn.Linear(16 * ctx, 128), torch.nn.Tanh(),
                               torch.nn.Linear(128, Vn))


def loss_of(model):
    return torch.nn.functional.cross_entropy(model(Xc), Yc)


def top_eig(model, iters=30, v0=None):
    params = [p for p in model.parameters()]
    vec = [torch.randn_like(p) for p in params] if v0 is None else v0
    lam = 0.0
    for _ in range(iters):
        nrm = torch.sqrt(sum((x ** 2).sum() for x in vec))
        vec = [x / nrm for x in vec]
        g = torch.autograd.grad(loss_of(model), params, create_graph=True)
        Hv = torch.autograd.grad(sum((gi * vi).sum() for gi, vi in zip(g, vec)), params)
        lam = float(sum((h * x).sum() for h, x in zip(Hv, vec)))
        vec = [h.detach() for h in Hv]
    return lam, vec


m0 = make()
n_char = sum(p.numel() for p in m0.parameters())
lam0, _ = top_eig(m0, iters=50)
res["char_init"] = {"params": n_char, "examples": int(len(Yc)), "top_eig": lam0, "loss": float(loss_of(m0))}
print(f"char model ({n_char:,} parameters, {len(Yc):,} examples): top Hessian eigenvalue at init {lam0:.3f}")

runs = {}
for lr in (0.5, 1.0, 2.0):
    model = make()
    opt = torch.optim.SGD(model.parameters(), lr=lr)
    track, vec = [], None
    for step in range(1001):
        if step % 50 == 0:
            lam, vec = top_eig(model, iters=50 if vec is None else 8, v0=vec)
            track.append({"step": step, "sharpness": lam, "loss": float(loss_of(model))})
        loss = loss_of(model)
        opt.zero_grad(); loss.backward(); opt.step()
    runs[str(lr)] = {"lr": lr, "limit": 2 / lr, "track": track}
    print(f"lr {lr}: sharpness " + ", ".join(f"{t['step']}: {t['sharpness']:.2f}" for t in track[::2]) +
          f"   (2/lr = {2 / lr:.2f}); loss {track[0]['loss']:.3f} -> {track[-1]['loss']:.3f}")
res["eos"] = runs
json.dump(res, open("results.json", "w"), indent=1)
