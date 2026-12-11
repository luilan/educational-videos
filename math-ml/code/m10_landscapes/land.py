"""Landscapes and minima: what the loss looks like along straight lines between weights.

    pip install -r requirements.txt
    python land.py           # writes results.json (a few minutes on a CPU)

1. By hand: f(x, y) = x^2 - y^2 has zero gradient at the origin but is a saddle (Hessian eigenvalues 2 and -2);
   f = (x^2 - 1)^2 + y^2 has two separate minima with a barrier between them.
2. A character-level model (previous 3 characters -> next, 15,697 parameters) trained on Tiny Shakespeare with Adam,
   minibatches of 512, 1500 steps. Loss (on held-out text) along straight lines:
   a. from the initialisation to the trained weights;
   b. between two runs from different initialisations;
   c. between two runs from the same initialisation with different minibatch orders;
   d. between two runs that share the first 300 steps and then split.
   The barrier = the highest loss on the line minus the average of the two ends.
3. The same pair as (b) after reordering run B's hidden units to best match run A's (a permutation of the 128 units
   leaves the function unchanged).
"""
import json

import numpy as np
import torch
from scipy.optimize import linear_sum_assignment

torch.set_num_threads(6)
res = {}

# 1. by hand
res["hand"] = {"saddle_hessian_eigs": [2.0, -2.0], "double_well_minima": [[-1, 0], [1, 0]], "double_well_barrier": 1.0}
print("x^2 - y^2: gradient 0 at (0, 0), Hessian eigenvalues 2, -2 (saddle). (x^2-1)^2 + y^2: minima (+-1, 0), barrier 1 at (0, 0)")

text = open("tiny_shakespeare.txt").read()
chars = sorted(set(text)); idx = {c: i for i, c in enumerate(chars)}
Vn, ctx = len(chars), 3


def windows(s):
    d = torch.tensor([idx[c] for c in s])
    return torch.stack([d[i:len(d) - ctx + i] for i in range(ctx)], 1), d[ctx:]


Xtr, Ytr = windows(text[:300000])
Xho, Yho = windows(text[-30000:])


def make(seed):
    torch.manual_seed(seed)
    return torch.nn.Sequential(torch.nn.Embedding(Vn, 16), torch.nn.Flatten(), torch.nn.Linear(16 * ctx, 128), torch.nn.Tanh(),
                               torch.nn.Linear(128, Vn))


def held(model):
    with torch.no_grad():
        return float(torch.nn.functional.cross_entropy(model(Xho), Yho))


def train(model, order_seed, steps, start=0, opt=None):
    opt = opt or torch.optim.Adam(model.parameters(), lr=3e-3)
    g = torch.Generator().manual_seed(order_seed)
    for s in range(start, steps):
        b = torch.randint(0, len(Ytr), (512,), generator=g)
        loss = torch.nn.functional.cross_entropy(model(Xtr[b]), Ytr[b])
        opt.zero_grad(); loss.backward(); opt.step()
    return model, opt


def vec(model):
    return torch.cat([p.detach().flatten() for p in model.parameters()])


def load(model, v):
    i = 0
    for p in model.parameters():
        n = p.numel(); p.data.copy_(v[i:i + n].view_as(p)); i += n


def line(va, vb, n=21):
    m = make(0)
    out = []
    for a in np.linspace(0, 1, n):
        load(m, (1 - a) * va + a * vb)
        out.append(held(m))
    return out


def barrier(ls):
    return float(max(ls) - (ls[0] + ls[-1]) / 2)


STEPS = 1500
init_A = vec(make(1))
A, _ = train(make(1), order_seed=10, steps=STEPS)
B, _ = train(make(2), order_seed=20, steps=STEPS)
C, _ = train(make(1), order_seed=30, steps=STEPS)
D0, optD = train(make(1), order_seed=10, steps=300)          # shared first 300 steps with A (same order seed)
import copy
D = copy.deepcopy(D0); optD2 = torch.optim.Adam(D.parameters(), lr=3e-3); optD2.load_state_dict(optD.state_dict())
g = torch.Generator().manual_seed(40)                       # then a different order
for s in range(300, STEPS):
    b = torch.randint(0, len(Ytr), (512,), generator=g)
    loss = torch.nn.functional.cross_entropy(D(Xtr[b]), Ytr[b])
    optD2.zero_grad(); loss.backward(); optD2.step()
ends = {k: held(m) for k, m in (("A", A), ("B", B), ("C", C), ("D", D))}
print("held-out loss of the trained runs:", {k: round(v, 4) for k, v in ends.items()}, f" uniform guess {np.log(Vn):.3f}")

lines = {"init_to_A": line(init_A, vec(A)), "A_to_B": line(vec(A), vec(B)), "A_to_C": line(vec(A), vec(C)),
         "A_to_D": line(vec(A), vec(D))}


# 3. permutation alignment of B's hidden units to A's
def hidden_feats(model):
    with torch.no_grad():
        return torch.tanh(model[2](model[1](model[0](Xho[:20000])))).numpy()


FA, FB = hidden_feats(A), hidden_feats(B)
FA_ = (FA - FA.mean(0)) / (FA.std(0) + 1e-8); FB_ = (FB - FB.mean(0)) / (FB.std(0) + 1e-8)
corr = FA_.T @ FB_ / len(FA_)
_, perm = linear_sum_assignment(-corr)
Bp = copy.deepcopy(B)
with torch.no_grad():
    Bp[2].weight.copy_(B[2].weight[perm]); Bp[2].bias.copy_(B[2].bias[perm])
    Bp[4].weight.copy_(B[4].weight[:, perm])
same = abs(held(Bp) - held(B))
lines["A_to_Bperm"] = line(vec(A), vec(Bp))
res["runs"] = {"steps": STEPS, "held_end": ends, "uniform": float(np.log(Vn)), "params": int(init_A.numel()),
               "perm_same_function_diff": same, "mean_matched_corr": float(corr[np.arange(128), perm].mean())}
res["lines"] = {k: {"loss": v, "barrier": barrier(v)} for k, v in lines.items()}
for k, v in lines.items():
    print(f"{k:11s}: ends {v[0]:.3f} / {v[-1]:.3f}, middle {v[10]:.3f}, max {max(v):.3f}, barrier {barrier(v):.3f}"
          + ("" if k != "init_to_A" else f", monotone decreasing: {all(a >= b for a, b in zip(v, v[1:]))}"))
print(f"permuted B computes the same function (held-out loss differs by {same:.1e}); matched-unit correlation {res['runs']['mean_matched_corr']:.3f}")
json.dump(res, open("results.json", "w"), indent=1)
