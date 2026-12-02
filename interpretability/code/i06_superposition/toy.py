"""Episode 6: superposition in a toy model (Elhage et al., "Toy Models of Superposition", 2022).

n features, m < n hidden dimensions: x' = ReLU(Wᵀ W x + b), with W an m × n matrix. Each feature is 0 with probability S
(the sparsity) and otherwise uniform in [0, 1]; feature i has importance 0.7^i in the loss Σ_i I_i (x_i − x'_i)².
Experiments:
  5 → 2      for sparsity 0, 0.7, 0.9, 0.97, 0.99: the 2-D direction of every feature (columns of W), how many features
             are represented (‖W_i‖ > 0.5), and how much they interfere (largest |W_i · W_j| between represented ones)
  20 → 5     features represented per dimension, against sparsity
Several random seeds per setting; the run with the lowest loss is kept (small models sometimes get stuck).

    python toy.py      # ~2 min on a CPU → toy.json
"""
import json
import math

import torch
import torch.nn.functional as F


def train(n, m, sparsity, steps=6000, seed=0, batch=1024):
    g = torch.Generator().manual_seed(seed)
    W = (torch.randn(m, n, generator=g) / math.sqrt(m)).requires_grad_()
    b = torch.zeros(n, requires_grad=True)
    imp = torch.tensor([0.7 ** i for i in range(n)])
    opt = torch.optim.Adam([W, b], 1e-2)
    for step in range(steps):
        x = torch.rand(batch, n, generator=g) * (torch.rand(batch, n, generator=g) >= sparsity)
        out = F.relu(x @ W.T @ W + b)
        loss = (imp * (x - out) ** 2).sum(-1).mean()
        opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        x = torch.rand(20000, n, generator=g) * (torch.rand(20000, n, generator=g) >= sparsity)
        loss = (imp * (x - F.relu(x @ W.T @ W + b)) ** 2).sum(-1).mean().item()
    return W.detach(), b.detach(), loss


def best(n, m, s, seeds=4):
    return min((train(n, m, s, seed=k) for k in range(seeds)), key=lambda r: r[2])


def main():
    torch.set_num_threads(4)
    out = {"five_in_two": [], "twenty_in_five": []}
    for s in (0.0, 0.7, 0.9, 0.97, 0.99):
        W, b, loss = best(5, 2, s)
        norms = W.norm(dim=0)
        rep = [i for i in range(5) if norms[i] > 0.5]
        inter = max([abs((W[:, i] @ W[:, j]).item()) for i in rep for j in rep if i < j], default=0.0)
        out["five_in_two"].append({"sparsity": s, "loss": loss, "W": W.T.tolist(), "bias": b.tolist(), "norms": norms.tolist(),
                                   "represented": len(rep), "max_interference": inter})
        print(f"5→2 S={s}: represented {len(rep)} norms {[round(x, 2) for x in norms.tolist()]} interference {inter:.2f} loss {loss:.4f}", flush=True)
    for s in (0.0, 0.5, 0.8, 0.9, 0.95, 0.98, 0.99, 0.995):
        W, b, loss = best(20, 5, s, seeds=2)
        rep = int((W.norm(dim=0) > 0.5).sum())
        out["twenty_in_five"].append({"sparsity": s, "represented": rep, "per_dimension": rep / 5, "loss": loss})
        print(f"20→5 S={s}: represented {rep} ({rep / 5:.1f} per dimension)", flush=True)
    json.dump(out, open("toy.json", "w"), indent=1)


if __name__ == "__main__":
    main()
