"""Episode 13, illusion 1: decodable is not the same as used (amnesic probing, Elazar et al. 2021).

On the adder (episode 1), at "=" after layer 1 (where episode 2's probes read the carry), train linear probes for:
  carry          a's units + b's units >= 10 (the sum needs it)
  a > b          which number is larger (the sum does not need it)
Then delete what each probe reads: project its direction out of the residual stream after layer 1 at every position,
retrain the probe on the cleaned activations and repeat (iterative nullspace projection, Ravfogel et al. 2020), 6 times,
measuring the probe and the adder's accuracy each time. Control: deleting 1-6 random directions (20 draws each).

    python decodable.py      # ~1 min on a CPU → decodable.json
"""
import json
import random

import torch
import torch.nn.functional as F

from adder import Q_LEN, Adder, encode, split, END


def batch(qs):
    rows = [encode(f"{a}+{b}={a + b}.") for a, b in qs]
    L = max(len(r) for r in rows)
    idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
    mask = torch.zeros(len(rows), L - 1, dtype=torch.bool)
    for j, r in enumerate(rows):
        mask[j, Q_LEN - 1:len(r) - 1] = True
    return idx, mask


def run(m, idx, P=None):
    """Forward pass; P (64x64 projection) applied to the residual stream after layer 1. Returns logits, resid1."""
    x = m.tok(idx) + m.pos(torch.arange(idx.shape[1]))
    x = m.blocks[0](x)
    r1 = x
    if P is not None:
        x = x @ P
    x = m.blocks[1](x)
    return m.head(m.ln(x)), r1


def accuracy(m, qs, P=None):
    idx, mask = batch(qs)
    with torch.no_grad():
        pred = run(m, idx[:, :-1], P)[0].argmax(-1)
    return ((pred == idx[:, 1:]) | ~mask).all(1).float().mean().item()


def probe(xtr, ytr, xte, yte):
    w = torch.zeros(xtr.shape[1], requires_grad=True)
    b = torch.zeros(1, requires_grad=True)
    opt = torch.optim.LBFGS([w, b], max_iter=300)

    def closure():
        opt.zero_grad()
        loss = F.binary_cross_entropy_with_logits(xtr @ w + b, ytr) + 1e-4 * (w ** 2).sum()
        loss.backward()
        return loss
    opt.step(closure)
    with torch.no_grad():
        return (((xte @ w + b) > 0).float() == yte).float().mean().item(), w.detach()


def main():
    torch.manual_seed(0)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    train, test = split()
    labels = {"carry": lambda a, b: (a % 10 + b % 10) >= 10, "a > b": lambda a, b: a > b}
    out = {"baseline_accuracy": accuracy(m, test), "properties": {}}
    with torch.no_grad():
        xtr = run(m, batch(train)[0][:, :-1])[1][:, Q_LEN - 1]
        xte = run(m, batch(test)[0][:, :-1])[1][:, Q_LEN - 1]
    mu = xtr.mean(0)
    for name, fn in labels.items():
        ytr = torch.tensor([fn(a, b) for a, b in train]).float()
        yte = torch.tensor([fn(a, b) for a, b in test]).float()
        majority = max(yte.mean().item(), 1 - yte.mean().item())
        P = torch.eye(64)
        steps = []
        for it in range(7):
            acc, w = probe((xtr - mu) @ P, ytr, (xte - mu) @ P, yte)
            steps.append({"directions_removed": it, "probe_accuracy": acc, "adder_accuracy": accuracy(m, test, P)})
            print(name, it, round(acc, 3), round(steps[-1]["adder_accuracy"], 3), flush=True)
            u = P @ w                                      # the direction the probe reads, in the original space
            u = u / u.norm()
            P = P @ (torch.eye(64) - torch.outer(u, u))
        out["properties"][name] = {"majority": majority, "steps": steps}
    rnd = {}
    for k in range(1, 7):
        accs = []
        for d in range(20):
            Q, _ = torch.linalg.qr(torch.randn(64, k, generator=torch.Generator().manual_seed(d)))
            accs.append(accuracy(m, test, torch.eye(64) - Q @ Q.T))
        rnd[k] = {"mean": sum(accs) / len(accs), "min": min(accs)}
        print("random", k, round(rnd[k]["mean"], 3), round(rnd[k]["min"], 3), flush=True)
    out["random_directions_adder_accuracy"] = rnd
    json.dump(out, open("decodable.json", "w"), indent=1)


if __name__ == "__main__":
    torch.set_num_threads(4)
    main()
