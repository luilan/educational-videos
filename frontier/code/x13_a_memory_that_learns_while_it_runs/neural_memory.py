"""Episode 13: a memory that learns while it runs (Titans-style neural memory), on a key-value stream.

A stream of facts arrives one at a time: (key, value) pairs of random unit vectors in 64 dimensions (a stand-in for
"1 glorp = 5 glorbs": the key names the rule, the value is its content). Some facts repeat; halfway through, 20% of
the keys get a new value (the rule changed). After every write the memory is asked about a fact seen earlier, and
its answer counts as right if the nearest value vector (cosine, among all values ever used) is the current one.

Memories, each given about the same number of stored numbers where it makes sense:
  window W         the last W pairs, read by attention (exact keys match): a context window
  hebbian          M += v kᵀ  (sum of outer products: never corrects, so old values pile up)
  delta (linear)   M += lr (v − M k) kᵀ: one gradient step on ‖M k − v‖² per write (a linear Titans memory without
                   momentum; the "delta rule")
  neural (Titans)  a 2-layer MLP memory updated at test time: surprise = ∇‖M(k) − v‖², momentum on the surprise,
                   and a forget gate (weight decay), as in Titans (Behrouz, Zhong, Mirrokni, arXiv 2501.00663)
Also measured: capacity (accuracy against the number of distinct facts, no changes) and generalization (facts that
follow a hidden rule; questions about keys never written). Hyperparameters of delta and neural were tuned on a
different stream (tune.py, seed 1).
Simplification (disclosed): keys and values are given; in Titans they are learned projections of the input.

    python neural_memory.py      # a few minutes on a CPU → results.json
"""
import json
import math
import sys
import time

import torch
import torch.nn.functional as F

D, N_KEYS, T, CHANGE_FRAC = 64, 400, 3000, 0.2


def make_stream(seed=0):
    g = torch.Generator().manual_seed(seed)
    keys = F.normalize(torch.randn(N_KEYS, D, generator=g), dim=-1)
    vals = F.normalize(torch.randn(N_KEYS, D, generator=g), dim=-1)
    new_vals = F.normalize(torch.randn(N_KEYS, D, generator=g), dim=-1)
    changed = torch.randperm(N_KEYS, generator=g)[: int(CHANGE_FRAC * N_KEYS)]
    is_changed = torch.zeros(N_KEYS, dtype=torch.bool)
    is_changed[changed] = True
    writes, queries = [], []
    seen = []
    for t in range(T):
        # early on mostly new keys, later mostly repeats
        if len(seen) < N_KEYS and (not seen or torch.rand(1, generator=g).item() < max(0.2, 1 - t / 1500)):
            k = len(seen)
            seen.append(k)
        else:
            k = seen[torch.randint(len(seen), (1,), generator=g).item()]
        writes.append(k)
        q = seen[torch.randint(len(seen), (1,), generator=g).item()]
        queries.append(q)
    return keys, vals, new_vals, is_changed, writes, queries


class Window:
    def __init__(self, w):
        self.w, self.K, self.V = w, [], []

    def write(self, k, v):
        self.K.append(k); self.V.append(v)
        self.K, self.V = self.K[-self.w:], self.V[-self.w:]

    def read(self, k):
        if not self.K:
            return torch.zeros(D)
        K, V = torch.stack(self.K), torch.stack(self.V)
        a = torch.softmax(20.0 * (K @ k), 0)         # sharp attention: exact key wins
        return a @ V


class Hebbian:
    def __init__(self):
        self.M = torch.zeros(D, D)

    def write(self, k, v):
        self.M += torch.outer(v, k)

    def read(self, k):
        return self.M @ k


class Delta:
    def __init__(self, lr=0.2):
        self.M, self.lr = torch.zeros(D, D), lr

    def write(self, k, v):
        self.M += self.lr * torch.outer(v - self.M @ k, k)

    def read(self, k):
        return self.M @ k


class Neural:
    """Titans-style: MLP memory, updated per write by a gradient step on the surprise, with momentum and forgetting."""
    def __init__(self, hidden=256, lr=0.1, momentum=0.5, forget=0.0, seed=0):
        g = torch.Generator().manual_seed(seed)
        self.W1 = torch.randn(hidden, D, generator=g) / math.sqrt(D)
        self.W2 = torch.zeros(D, hidden)
        self.S1, self.S2 = torch.zeros_like(self.W1), torch.zeros_like(self.W2)
        self.lr, self.mom, self.forget = lr, momentum, forget
        self.surprise = []

    def f(self, k, W1=None, W2=None):
        W1 = self.W1 if W1 is None else W1
        W2 = self.W2 if W2 is None else W2
        return W2 @ F.silu(W1 @ k)

    def write(self, k, v):
        W1, W2 = self.W1.clone().requires_grad_(), self.W2.clone().requires_grad_()
        loss = ((self.f(k, W1, W2) - v) ** 2).sum()
        g1, g2 = torch.autograd.grad(loss, (W1, W2))
        self.surprise.append(loss.item())
        self.S1 = self.mom * self.S1 - self.lr * g1
        self.S2 = self.mom * self.S2 - self.lr * g2
        self.W1 = (1 - self.forget) * self.W1 + self.S1
        self.W2 = (1 - self.forget) * self.W2 + self.S2

    def read(self, k):
        with torch.no_grad():
            return self.f(k)


def run(mem, stream):
    keys, vals, new_vals, is_changed, writes, queries = stream
    allv = torch.cat([vals, new_vals])
    half = T // 2
    res = {"retention": [], "adaptation": [], "curve": []}
    for t, (w, q) in enumerate(zip(writes, queries)):
        cur = new_vals if t >= half else vals
        v = new_vals[w] if (t >= half and is_changed[w]) else vals[w]
        mem.write(keys[w], v)
        want = new_vals[q] if (t >= half and is_changed[q]) else vals[q]
        out = mem.read(keys[q])
        pred = torch.argmax(allv @ F.normalize(out, dim=-1)).item()
        target = (N_KEYS + q) if (t >= half and is_changed[q]) else q
        ok = pred == target
        kind = "adaptation" if (t >= half and is_changed[q]) else "retention"
        res[kind].append(ok)
        res["curve"].append(ok)
    out = {k: sum(v) / max(1, len(v)) for k, v in res.items() if k != "curve"}
    c = res["curve"]
    out["curve"] = [sum(c[i:i + 100]) / 100 for i in range(0, T, 100)]
    return out


def capacity(mk, n_keys, steps=2000, seed=2):
    """No changes: n_keys facts written over and over in random order; accuracy over the last 500 steps."""
    g = torch.Generator().manual_seed(seed)
    keys = F.normalize(torch.randn(n_keys, D, generator=g), dim=-1)
    vals = F.normalize(torch.randn(n_keys, D, generator=g), dim=-1)
    mem, hits = mk(), []
    for t in range(steps):
        w = t if t < n_keys else torch.randint(n_keys, (1,), generator=g).item()
        mem.write(keys[w], vals[w])
        if t >= steps - 500:
            q = torch.randint(min(t + 1, n_keys), (1,), generator=g).item()
            hits.append(torch.argmax(vals @ F.normalize(mem.read(keys[q]), dim=-1)).item() == q)
    return sum(hits) / len(hits)


def generalization(mk, rule="relu", n_train=300, n_test=200, seed=3):
    """Facts follow a hidden rule. "relu": value = normalize(R2 relu(R1 key)) (nonlinear, but with a large linear part);
    "square": value = normalize(R2 ((R1 key)² − mean)) (an even function: no linear part at all). Write n_train facts
    once, then ask about n_test keys never written; right if the nearest value among all train+test values is the
    true one. Returns (accuracy on written keys, accuracy on new keys)."""
    g = torch.Generator().manual_seed(seed)
    R1 = torch.randn(64, D, generator=g) * 1.5 / math.sqrt(D)
    R2 = torch.randn(D, 64, generator=g) / math.sqrt(64)
    keys = F.normalize(torch.randn(n_train + n_test, D, generator=g), dim=-1)
    if rule == "relu":
        vals = F.normalize(torch.relu(keys @ R1.T) @ R2.T, dim=-1)
    else:
        h = (keys @ R1.T) ** 2
        vals = F.normalize((h - h.mean(0)) @ R2.T, dim=-1)
    mem = mk()
    for i in range(n_train):
        mem.write(keys[i], vals[i])
    acc = lambda idx: sum(torch.argmax(vals @ F.normalize(mem.read(keys[i]), dim=-1)).item() == i for i in idx) / len(idx)
    return acc(range(n_train)), acc(range(n_train, n_train + n_test))


def main():
    torch.manual_seed(0)
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
    stream = make_stream()
    mems = {"window 32": lambda: Window(32), "window 256": lambda: Window(256), "hebbian": Hebbian,
            "delta (linear)": Delta, "neural (Titans-style)": Neural}
    sizes = {"window 32": 32 * 2 * D, "window 256": 256 * 2 * D, "hebbian": D * D, "delta (linear)": D * D,
             "neural (Titans-style)": 2 * 256 * D}
    out = {"D": D, "keys": N_KEYS, "T": T, "stored_numbers": sizes, "runs": {}, "capacity": {}, "generalization": {}}
    for name, mk in mems.items():
        t0 = time.time()
        r = run(mk(), stream)
        out["runs"][name] = r
        out["capacity"][name] = {n: capacity(mk, n) for n in (16, 64, 256, 1024)}
        seen, new = generalization(mk, "relu")
        sq_seen, sq_new = generalization(mk, "square")
        out["generalization"][name] = {"seen": seen, "new": new, "square_seen": sq_seen, "square_new": sq_new}
        print(f"{name:24s} stream: retention {r['retention']:.3f} adaptation {r['adaptation']:.3f} | capacity "
              f"{ {n: round(v, 2) for n, v in out['capacity'][name].items()} } | rule: seen {seen:.2f} new {new:.2f} "
              f"| squared rule: seen {sq_seen:.2f} new {sq_new:.2f} "
              f"({time.time() - t0:.0f}s)", flush=True)
    json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
