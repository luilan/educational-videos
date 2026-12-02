"""Episode 2: linear probes, and the control that keeps them honest.

Activations: the adder's residual stream at the "=" position (where it writes the first digit), before layer 1,
after layer 1 and after layer 2, for all 7,100 training sums and the 1,000 test sums (episode 1's split).
Properties to read:
  carry        a's units + b's units ≥ 10 (2 classes)
  first digit  the first character of the answer (10 classes)
  a units      a's units digit, an input the model must fetch (10 classes)
Probes: linear (logistic regression) and, for comparison, an MLP probe (one hidden layer of 256), trained on the
training sums, scored on the test sums.
Control task (Hewitt & Liang 2019): give every (a units, b units) pair a random but fixed label with the same number of
classes and the same balance as the carry; a probe that scores high on it is learning by itself, not reading the
model. Selectivity = accuracy on the real property − accuracy on the control.

    python probes.py      # ~2 min on a CPU → probes.json (needs adder.pt from episode 1)
"""
import json
import random

import torch
import torch.nn as nn
import torch.nn.functional as F

from adder import Adder, Q_LEN, encode, split

STAGES = ["resid.0", "resid.1", "resid.2"]


def features(m, qs):
    rows = torch.tensor([encode(f"{a}+{b}=") for a, b in qs])
    rec = {}
    with torch.no_grad():
        m(rows, rec)
    return {s: rec[s][:, Q_LEN - 1] for s in STAGES}


def labels(qs, control_map):
    carry = torch.tensor([int(a % 10 + b % 10 >= 10) for a, b in qs])
    first = torch.tensor([int(str(a + b)[0]) for a, b in qs])
    a_units = torch.tensor([a % 10 for a, b in qs])
    control = torch.tensor([control_map[(a % 10, b % 10)] for a, b in qs])
    return {"carry": (carry, 2), "first digit": (first, 10), "a units": (a_units, 10), "control (random carry)": (control, 2)}


def train_probe(Xtr, ytr, Xte, yte, classes, kind="linear", steps=1500, seed=0):
    torch.manual_seed(seed)
    mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-6
    Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
    net = nn.Linear(Xtr.shape[1], classes) if kind == "linear" else nn.Sequential(nn.Linear(Xtr.shape[1], 256), nn.ReLU(), nn.Linear(256, classes))
    opt = torch.optim.Adam(net.parameters(), 1e-2 if kind == "linear" else 3e-3, weight_decay=1e-4)
    for _ in range(steps):
        loss = F.cross_entropy(net(Xtr), ytr)
        opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        return {"train": (net(Xtr).argmax(-1) == ytr).float().mean().item(), "test": (net(Xte).argmax(-1) == yte).float().mean().item()}


def main():
    torch.set_num_threads(4)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    tr, te = split()
    rng = random.Random(1)
    pairs = [(i, j) for i in range(10) for j in range(10)]
    n_carry = sum(i + j >= 10 for i, j in pairs)                         # 45 of 100 pairs carry
    flags = [1] * n_carry + [0] * (100 - n_carry)
    rng.shuffle(flags)
    control_map = dict(zip(pairs, flags))
    Ftr, Fte = features(m, tr), features(m, te)
    Ltr, Lte = labels(tr, control_map), labels(te, control_map)
    out = {"train": len(tr), "test": len(te), "majority": {}, "probes": {}}
    for name, (y, k) in Lte.items():
        out["majority"][name] = max((y == c).float().mean().item() for c in range(k))
    for kind in ("linear", "mlp"):
        for name in Ltr:
            for s in STAGES:
                r = train_probe(Ftr[s], Ltr[name][0], Fte[s], Lte[name][0], Ltr[name][1], kind)
                out["probes"][f"{kind}|{name}|{s}"] = r
                print(f"{kind:6s} {name:24s} {s}: train {r['train']:.3f} test {r['test']:.3f}", flush=True)
    json.dump(out, open("probes.json", "w"), indent=1)
    print("majority", {k: round(v, 3) for k, v in out["majority"].items()})


if __name__ == "__main__":
    main()
