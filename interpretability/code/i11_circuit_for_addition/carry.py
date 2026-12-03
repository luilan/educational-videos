"""Episode 11, part 3: is the carry stored in one neuron, or spread across many?

At "=" (where the first answer digit is predicted) take layer-1 MLP neuron activations. Rank neurons by how well they
separate sums with a carry from sums without (difference of means / standard deviation, on the training sums); fit a
logistic-regression probe on the top k neurons (training sums) and score it on the test sums, for k = 1 ... 256. A probe
on k random neurons as the control.

    python carry.py      # ~1 min on a CPU → carry.json
"""
import json
import random

import torch

from adder import Q_LEN, Adder, split
from circuit import batch, forward


def acts(m, qs):
    rec = {}
    idx, _ = batch(qs)
    with torch.no_grad():
        forward(m, idx[:, :-1], rec=rec)
    return rec["neurons1"][:, Q_LEN - 1], torch.tensor([(a % 10 + b % 10) >= 10 for a, b in qs]).float()


def probe(xtr, ytr, xte, yte):
    mu, sd = xtr.mean(0), xtr.std(0) + 1e-6
    xtr, xte = (xtr - mu) / sd, (xte - mu) / sd
    w = torch.zeros(xtr.shape[1], requires_grad=True)
    b = torch.zeros(1, requires_grad=True)
    opt = torch.optim.LBFGS([w, b], max_iter=200)

    def closure():
        opt.zero_grad()
        loss = torch.nn.functional.binary_cross_entropy_with_logits(xtr @ w + b, ytr) + 1e-3 * (w ** 2).sum()
        loss.backward()
        return loss
    opt.step(closure)
    with torch.no_grad():
        return (((xte @ w + b) > 0).float() == yte).float().mean().item()


def main():
    torch.manual_seed(0)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    train, test = split()
    xtr, ytr = acts(m, train)
    xte, yte = acts(m, test)
    sep = ((xtr[ytr == 1].mean(0) - xtr[ytr == 0].mean(0)) / (xtr.std(0) + 1e-6)).abs()
    order = sep.argsort(descending=True)
    out = {"majority": max(yte.mean().item(), 1 - yte.mean().item()), "top_separation": sep[order[:5]].tolist(),
           "top_neurons": order[:5].tolist(), "by_k": []}
    for k in (1, 2, 5, 10, 20, 50, 100, 256):
        top = probe(xtr[:, order[:k]], ytr, xte[:, order[:k]], yte)
        rnd = []
        for d in range(10):
            sel = torch.tensor(random.Random(d).sample(range(256), k))
            rnd.append(probe(xtr[:, sel], ytr, xte[:, sel], yte))
        out["by_k"].append({"k": k, "top": top, "random_mean": sum(rnd) / len(rnd)})
        print(k, round(top, 3), round(sum(rnd) / len(rnd), 3), flush=True)
    json.dump(out, open("carry.json", "w"), indent=1)


if __name__ == "__main__":
    main()
