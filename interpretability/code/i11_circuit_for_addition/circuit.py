"""Episode 11: a circuit for addition. Which parts of the adder (episode 1) does addition actually use?

Components: the 8 attention heads (2 layers x 4) and the 512 MLP neurons (2 layers x 256). Ablating a component =
replacing its output with its mean over many sums (mean ablation: the component stops carrying information about this
particular sum, but the rest of the model still gets the activation size it expects).

1. Accuracy = the whole answer right (every answer character predicted correctly given the right prefix, which is the
   same as greedy decoding getting it right). Baseline on the 1,000 held-out test sums.
2. Ablate each head and each neuron alone: the accuracy left.
3. A minimal circuit: on 1,000 training sums (the "search" set), sort components from least to most important and try
   removing each in turn; keep it removed if accuracy stays >= 95% of the baseline. Then check the circuit on the
   held-out test sums (a circuit found and scored on the same sums could overfit them).
4. Control: random circuits with the same number of heads and neurons in each layer (20 draws).
6. Where each head looks from "=" (average attention over the test sums).
5. A carry neuron: the neuron whose activation at "=" (where the first answer digit is predicted) best separates sums
   with a carry from sums without; ablate it alone and compare accuracy on sums with and without a carry.

    python circuit.py      # ~1 min on a CPU → circuit.json (needs adder.pt from adder.py)
"""
import json
import random

import torch
import torch.nn.functional as F

from adder import END, HEADS, LAYERS, Q_LEN, VOCAB, Adder, encode, split

D_HEAD = 64 // HEADS


def batch(qs):
    rows = [encode(f"{a}+{b}={a + b}.") for a, b in qs]
    L = max(len(r) for r in rows)
    idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
    mask = torch.zeros(len(rows), L - 1, dtype=torch.bool)
    for j, r in enumerate(rows):
        mask[j, Q_LEN - 1:len(r) - 1] = True
    return idx, mask


def forward(m, idx, ablate=None, means=None, rec=None):
    """ablate: {"heads": {(layer, head)}, "neurons": {layer: LongTensor}}; means from a recording run."""
    ablate = ablate or {"heads": set(), "neurons": {}}
    x = m.tok(idx) + m.pos(torch.arange(idx.shape[1]))
    B, T = idx.shape
    for li, b in enumerate(m.blocks, 1):
        q, k, v = b.qkv(b.ln1(x)).view(B, T, 3, HEADS, D_HEAD).permute(2, 0, 3, 1, 4)
        att = ((q @ k.transpose(-1, -2)) / D_HEAD ** 0.5).masked_fill(b.mask[:T, :T], float("-inf")).softmax(-1)
        heads = att @ v                                                    # [B, H, T, dh]
        if rec is not None:
            rec[f"heads{li}"], rec[f"att{li}"] = heads, att
        for (l, h) in ablate["heads"]:
            if l == li:
                heads = heads.clone()
                heads[:, h] = means[f"heads{li}"][h][:T]
        x = x + b.proj(heads.transpose(1, 2).reshape(B, T, -1))
        n = F.gelu(b.fc(b.ln2(x)))                                         # [B, T, 256]
        if rec is not None:
            rec[f"neurons{li}"] = n
        idxs = ablate["neurons"].get(li)
        if idxs is not None and len(idxs):
            n = n.clone()
            n[:, :, idxs] = means[f"neurons{li}"][:T][:, idxs]
        x = x + b.out(n)
    return m.head(m.ln(x))


def correct(m, qs, ablate=None, means=None):
    idx, mask = batch(qs)
    with torch.no_grad():
        pred = forward(m, idx[:, :-1], ablate, means).argmax(-1)
    ok = ((pred == idx[:, 1:]) | ~mask).all(1)
    return ok


def acc(m, qs, ablate=None, means=None):
    return correct(m, qs, ablate, means).float().mean().item()


def main():
    torch.manual_seed(0)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    train, test = split()
    rng = random.Random(0)
    search = rng.sample(train, 1000)
    # means over the training sums, per position
    rec = {}
    idx, _ = batch(train)
    with torch.no_grad():
        forward(m, idx[:, :-1], rec=rec)
    means = {}
    for li in range(1, LAYERS + 1):
        means[f"heads{li}"] = rec[f"heads{li}"].mean(0)                    # [H, T, dh]
        means[f"neurons{li}"] = rec[f"neurons{li}"].mean(0)                # [T, 256]
    out = {"test_sums": len(test), "search_sums": len(search)}
    base_test, base_search = acc(m, test), acc(m, search)
    out["baseline"] = {"test": base_test, "search": base_search}
    print("baseline", base_test, base_search, flush=True)

    comps = [("head", l, h) for l in (1, 2) for h in range(HEADS)] + [("neuron", l, n) for l in (1, 2) for n in range(256)]

    def ab(cs):
        a = {"heads": set(), "neurons": {}}
        for kind, l, i in cs:
            if kind == "head":
                a["heads"].add((l, i))
            else:
                a["neurons"].setdefault(l, []).append(i)
        a["neurons"] = {l: torch.tensor(v) for l, v in a["neurons"].items()}
        return a

    single = {}
    for c in comps:
        single[c] = acc(m, search, ab([c]), means)
    single_test = {c: acc(m, test, ab([c]), means) for c in comps}
    out["single_heads"] = {f"L{l}H{i}": single_test[("head", l, i)] for (k, l, i) in comps if k == "head"}
    neu = {f"L{l}N{i}": single_test[("neuron", l, i)] for (k, l, i) in comps if k == "neuron"}
    out["single_neurons_sorted"] = sorted(neu.items(), key=lambda kv: kv[1])[:30]
    drops = sorted(base_test - v for v in neu.values())
    out["neuron_drop_counts"] = {"over_1pt": sum(d > 0.01 for d in drops), "over_5pt": sum(d > 0.05 for d in drops),
                                 "over_20pt": sum(d > 0.20 for d in drops), "total": len(drops)}
    print("heads", {k: round(v, 3) for k, v in out["single_heads"].items()}, flush=True)
    print("neurons", out["neuron_drop_counts"], out["single_neurons_sorted"][:10], flush=True)

    # greedy pruning on the search set
    target = 0.95 * base_search
    order = sorted(comps, key=lambda c: -single[c])                        # least important first
    removed = []
    for c in order:
        if acc(m, search, ab(removed + [c]), means) >= target:
            removed.append(c)
    kept = [c for c in comps if c not in removed]
    circ_search, circ_test = acc(m, search, ab(removed), means), acc(m, test, ab(removed), means)
    count = {"heads": {l: sum(1 for k, ll, _ in kept if k == "head" and ll == l) for l in (1, 2)},
             "neurons": {l: sum(1 for k, ll, _ in kept if k == "neuron" and ll == l) for l in (1, 2)}}
    out["circuit"] = {"kept": [f"L{l}{'H' if k == 'head' else 'N'}{i}" for k, l, i in kept], "count": count,
                      "accuracy_search": circ_search, "accuracy_test": circ_test, "target_search": target}
    print("circuit", count, circ_search, circ_test, flush=True)

    # control: random circuits with the same counts per layer
    ctrl = []
    for d in range(20):
        r = random.Random(100 + d)
        keep = []
        for l in (1, 2):
            keep += [("head", l, h) for h in r.sample(range(HEADS), count["heads"][l])]
            keep += [("neuron", l, n) for n in r.sample(range(256), count["neurons"][l])]
        ctrl.append(acc(m, test, ab([c for c in comps if c not in keep]), means))
    out["random_circuits_test"] = ctrl
    print("random circuits", round(sum(ctrl) / len(ctrl), 3), round(max(ctrl), 3), flush=True)
    # nothing kept at all: every component mean-ablated
    out["everything_ablated_test"] = acc(m, test, ab(comps), means)

    # the carry neuron: activation at "=" (position Q_LEN-1)
    carry = torch.tensor([(a % 10 + b % 10) >= 10 for a, b in test])
    idx, _ = batch(test)
    rec = {}
    with torch.no_grad():
        forward(m, idx[:, :-1], rec=rec)
    best = None
    for l in (1, 2):
        act = rec[f"neurons{l}"][:, Q_LEN - 1]                            # [N, 256]
        mc, mn = act[carry].mean(0), act[~carry].mean(0)
        sd = act.std(0) + 1e-6
        sep = (mc - mn) / sd
        for n in range(256):
            if best is None or abs(sep[n]) > abs(best[2]):
                best = (l, n, sep[n].item())
    l, n, sep = best
    a = rec[f"neurons{l}"][:, Q_LEN - 1, n]
    thr_acc = max(((a > t) == carry).float().mean().item() for t in a.tolist()) if sep > 0 else \
        max(((a < t) == carry).float().mean().item() for t in a.tolist())
    ok = correct(m, test, ab([("neuron", l, n)]), means)
    ok0 = correct(m, test)
    out["carry_neuron"] = {"neuron": f"L{l}N{n}", "separation_sd": sep, "threshold_accuracy": thr_acc,
                           "in_circuit": ("neuron", l, n) in kept,
                           "mean_with_carry": a[carry].mean().item(), "mean_without": a[~carry].mean().item(),
                           "hist_with": torch.histc(a[carry], 20, a.min().item(), a.max().item()).tolist(),
                           "hist_without": torch.histc(a[~carry], 20, a.min().item(), a.max().item()).tolist(),
                           "range": [a.min().item(), a.max().item()],
                           "accuracy_intact": {"carry": ok0[carry].float().mean().item(), "no_carry": ok0[~carry].float().mean().item()},
                           "accuracy_ablated": {"carry": ok[carry].float().mean().item(), "no_carry": ok[~carry].float().mean().item()},
                           "carry_sums": int(carry.sum())}
    out["attention_at_eq"] = {"positions": ["a tens", "a units", "+", "b tens", "b units", "="],
                              "heads": {f"L{l}H{h}": rec[f"att{l}"][:, h, Q_LEN - 1, :Q_LEN].mean(0).tolist()
                                        for l in (1, 2) for h in range(HEADS)}}
    print("carry neuron", {k: v for k, v in out["carry_neuron"].items() if not k.startswith("hist")}, flush=True)
    json.dump(out, open("circuit.json", "w"), indent=1)


if __name__ == "__main__":
    main()
