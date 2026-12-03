"""Episode 11, part 2: a circuit found by optimisation instead of one component at a time.

Each neuron gets a gate s in [0, 1] (sigmoid of a learned logit): neuron' = mean + s * (neuron - mean), so s = 0 is mean
ablation. Heads stay intact (episode: 7 of 8 heads are needed on their own). Train the gate logits (the model frozen) on
the training sums with loss = cross-entropy on the answer + lam * (average gate), then keep the neurons with s > 0.5 and
mean-ablate the rest. Accuracy on the held-out test sums, and random circuits with the same number of neurons per layer.
Also: each whole MLP mean-ablated.

    python mask.py      # ~5 min on a CPU → mask.json
"""
import json
import random

import torch
import torch.nn.functional as F

from adder import HEADS, Q_LEN, VOCAB, Adder, split
from circuit import D_HEAD, acc, batch, forward


def gated_forward(m, idx, gates, means):
    x = m.tok(idx) + m.pos(torch.arange(idx.shape[1]))
    B, T = idx.shape
    for li, b in enumerate(m.blocks, 1):
        q, k, v = b.qkv(b.ln1(x)).view(B, T, 3, HEADS, D_HEAD).permute(2, 0, 3, 1, 4)
        att = ((q @ k.transpose(-1, -2)) / D_HEAD ** 0.5).masked_fill(b.mask[:T, :T], float("-inf")).softmax(-1)
        x = x + b.proj((att @ v).transpose(1, 2).reshape(B, T, -1))
        n = F.gelu(b.fc(b.ln2(x)))
        mu = means[f"neurons{li}"][:T]
        n = mu + gates[li - 1] * (n - mu)
        x = x + b.out(n)
    return m.head(m.ln(x))


def main():
    torch.manual_seed(0)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    for p in m.parameters():
        p.requires_grad_(False)
    train, test = split()
    rec = {}
    idx, _ = batch(train)
    with torch.no_grad():
        forward(m, idx[:, :-1], rec=rec)
    means = {f"neurons{l}": rec[f"neurons{l}"].mean(0) for l in (1, 2)}
    means.update({f"heads{l}": rec[f"heads{l}"].mean(0) for l in (1, 2)})
    out = {"whole_mlp_ablated": {}}
    for l in (1, 2):
        out["whole_mlp_ablated"][f"layer{l}"] = acc(m, test, {"heads": set(), "neurons": {l: torch.arange(256)}}, means)
    print("whole MLP ablated", out["whole_mlp_ablated"], flush=True)
    out["runs"] = []
    for lam in (0.02, 0.05, 0.1, 0.2):
        logits = torch.full((2, 256), 3.0, requires_grad=True)
        opt = torch.optim.Adam([logits], 0.05)
        rng = random.Random(0)
        for step in range(1500):
            qs = [train[rng.randrange(len(train))] for _ in range(256)]
            idx, mask = batch(qs)
            g = torch.sigmoid(logits)
            lo = gated_forward(m, idx[:, :-1], g, means)
            ce = (F.cross_entropy(lo.reshape(-1, VOCAB), idx[:, 1:].reshape(-1), reduction="none").view_as(mask) * mask).sum() / mask.sum()
            loss = ce + lam * g.mean() * 10
            opt.zero_grad(); loss.backward(); opt.step()
        keep = torch.sigmoid(logits) > 0.5
        counts = keep.sum(1).tolist()
        abl = {"heads": set(), "neurons": {l: (~keep[l - 1]).nonzero().flatten() for l in (1, 2)}}
        a_test = acc(m, test, abl, means)
        a_train = acc(m, train[:1000], abl, means)
        ctrl = []
        for d in range(20):
            r = random.Random(100 + d)
            ab = {"heads": set(), "neurons": {}}
            for l in (1, 2):
                kept = set(r.sample(range(256), counts[l - 1]))
                ab["neurons"][l] = torch.tensor([n for n in range(256) if n not in kept], dtype=torch.long)
            ctrl.append(acc(m, test, ab, means))
        run = {"lam": lam, "neurons_kept": counts, "accuracy_test": a_test, "accuracy_train": a_train, "ce": ce.item(),
               "kept": {l: keep[l - 1].nonzero().flatten().tolist() for l in (1, 2)},
               "random_test_mean": sum(ctrl) / len(ctrl), "random_test_max": max(ctrl)}
        out["runs"].append(run)
        print({k: v for k, v in run.items() if k != "kept"}, flush=True)
        json.dump(out, open("mask.json", "w"), indent=1)


if __name__ == "__main__":
    main()
