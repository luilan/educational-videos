"""Episode 14 (finale): do we understand the adder? Two tests of our explanation from episodes 1-13.

PREDICT  The story says the adder computes the digits, the carry and the answer digits. How much of its activations do
         those variables explain? Linear regression from the variables (one-hot digits, carry, one-hot answer digits)
         to the residual stream at "=" (where the first answer digit is predicted), after layer 1 and after layer 2
         (before layer 1 it is the same for every sum); fitted on the 7,100 training sums, R² (variance explained) on the 1,000 test sums.
CONTROL  If the carry really is a variable inside the adder, we can set it (an interchange intervention, Geiger et al.
         2021): take a sum, run a second sum that differs only in its units digits and has the opposite carry, and copy
         only the carry subspace of the residual stream after layer 1 (at every position) from the second run into the
         first, at "=" only or at every question position. The story predicts the first answer digit moves by one
         (23+45=68 → 7). Sums from 20 to 89, so both answers have two digits. Carry subspace = the directions found by
         iterative probing (episode 13), k = 1..8; control: random subspaces of the same size (20 draws); and the whole
         residual stream (all 64 directions).

    python understand.py      # ~2 min on a CPU → understand.json
"""
import json
import random

import torch
import torch.nn.functional as F

from adder import END, Q_LEN, Adder, decode, encode, split


def rows_of(qs):
    return torch.tensor([encode(f"{a}+{b}=") for a, b in qs])


def resid1(m, idx):
    x = m.tok(idx) + m.pos(torch.arange(idx.shape[1]))
    return x, m.blocks[0](x)


def generate(m, idx, patch=None):
    """Greedy answer; patch(x1, prefix_len) edits the residual stream after layer 1 for the question positions."""
    out = idx
    for _ in range(4):
        x0 = m.tok(out) + m.pos(torch.arange(out.shape[1]))
        x1 = m.blocks[0](x0)
        if patch is not None:
            x1 = patch(x1)
        x2 = m.blocks[1](x1)
        nxt = m.head(m.ln(x2))[:, -1].argmax(-1, keepdim=True)
        out = torch.cat([out, nxt], 1)
    res = []
    for r in out[:, Q_LEN:].tolist():
        s = decode(r)
        res.append(s[:s.index(".")] if "." in s else s)
    return res


def onehot(v, n=10):
    return F.one_hot(torch.tensor(v), n).float()


def features(qs, level):
    cols = []
    for a, b in qs:
        f = [onehot(a // 10), onehot(a % 10), onehot(b // 10), onehot(b % 10)]
        if level >= 1:
            f.append(torch.tensor([float((a % 10 + b % 10) >= 10)]))
        if level >= 2:
            s = a + b
            f += [onehot(s // 100, 2), onehot((s // 10) % 10), onehot(s % 10)]
        cols.append(torch.cat(f))
    return torch.stack(cols)


def r2(xtr, ytr, xte, yte):
    X = torch.cat([xtr, torch.ones(len(xtr), 1)], 1)
    W = torch.linalg.lstsq(X, ytr).solution
    pred = torch.cat([xte, torch.ones(len(xte), 1)], 1) @ W
    return 1 - ((yte - pred) ** 2).sum().item() / ((yte - yte.mean(0)) ** 2).sum().item()


def probe_dir(x, y):
    w = torch.zeros(x.shape[1], requires_grad=True)
    b = torch.zeros(1, requires_grad=True)
    opt = torch.optim.LBFGS([w, b], max_iter=300)

    def closure():
        opt.zero_grad()
        loss = F.binary_cross_entropy_with_logits(x @ w + b, y) + 1e-4 * (w ** 2).sum()
        loss.backward()
        return loss
    opt.step(closure)
    return w.detach()


def main():
    torch.manual_seed(0)
    torch.set_num_threads(4)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    train, test = split()
    out = {}
    # ---------------- PREDICT
    with torch.no_grad():
        acts = {}
        for name, qs in (("train", train), ("test", test)):
            x0, x1 = resid1(m, rows_of(qs))
            x2 = m.blocks[1](x1)
            acts[name] = {"after layer 1": x1[:, Q_LEN - 1], "after layer 2": x2[:, Q_LEN - 1]}
    levels = {"the four input digits": 0, "+ the carry": 1, "+ the answer digits": 2}
    out["predict_r2"] = {}
    for stage in acts["test"]:
        out["predict_r2"][stage] = {}
        for lname, lv in levels.items():
            out["predict_r2"][stage][lname] = r2(features(train, lv), acts["train"][stage], features(test, lv), acts["test"][stage])
        print(stage, {k: round(v, 3) for k, v in out["predict_r2"][stage].items()}, flush=True)
    # ---------------- CONTROL
    carry = lambda a, b: (a % 10 + b % 10) >= 10
    xtr = acts["train"]["after layer 1"]
    ytr = torch.tensor([carry(a, b) for a, b in train]).float()
    mu = xtr.mean(0)
    dirs = []
    P = torch.eye(64)
    for k in range(8):
        w = probe_dir((xtr - mu) @ P, ytr)
        u = P @ w
        u = u / u.norm()
        for d in dirs:                                     # keep the basis orthonormal
            u = u - (u @ d) * d
        u = u / u.norm()
        dirs.append(u)
        P = P @ (torch.eye(64) - torch.outer(u, u))
    rng = random.Random(0)
    pairs = []
    for a, b in test:
        s = a + b
        if not (20 <= s < 90):
            continue                                       # both s and s +/- 10 have two digits
        for _ in range(50):                                # a second sum: same tens digits, new units digits, opposite carry
            a2, b2 = (a // 10) * 10 + rng.randrange(10), (b // 10) * 10 + rng.randrange(10)
            if carry(a2, b2) != carry(a, b):
                pairs.append(((a, b), (a2, b2)))
                break
    base_q = [p[0] for p in pairs]
    src_q = [p[1] for p in pairs]
    first_same = torch.tensor([(a + b) // 10 for a, b in base_q])
    first_want = first_same + torch.tensor([-1 if carry(a, b) else 1 for a, b in base_q])
    with torch.no_grad():
        x0b, base1 = resid1(m, rows_of(base_q))
        _, src1 = resid1(m, rows_of(src_q))

    def first_digit(x1):
        with torch.no_grad():
            return m.head(m.ln(m.blocks[1](x1)))[:, Q_LEN - 1].argmax(-1)

    def run(Q, where):
        x1 = base1.clone()
        d = (src1 - base1) @ Q @ Q.T
        if where == "=":
            x1[:, Q_LEN - 1] += d[:, Q_LEN - 1]
        else:
            x1 = x1 + d
        f = first_digit(x1)
        return (f == first_want).float().mean().item(), (f == first_same).float().mean().item()
    out["control"] = {"pairs": len(pairs), "example": {"base": f"{base_q[0][0]}+{base_q[0][1]}", "source": f"{src_q[0][0]}+{src_q[0][1]}"},
                      "intact_first_digit_right": (first_digit(base1) == first_same).float().mean().item()}
    for where in ("=", "all positions"):
        rows = []
        for k in range(1, 9):
            Q = torch.stack(dirs[:k], 1)
            mv, un = run(Q, where)
            rnd = [run(torch.linalg.qr(torch.randn(64, k, generator=torch.Generator().manual_seed(d)))[0], where)[0] for d in range(20)]
            rows.append({"k": k, "moved": mv, "unchanged": un, "random_moved_mean": sum(rnd) / len(rnd), "random_moved_max": max(rnd)})
            print(where, "k", k, "moved", round(mv, 3), "unchanged", round(un, 3), "random", round(sum(rnd) / len(rnd), 3), round(max(rnd), 3), flush=True)
        whole = run(torch.eye(64), where)
        out["control"][where] = {"by_k": rows, "whole_stream": {"moved": whole[0], "unchanged": whole[1]}}
        print(where, "whole stream", whole, flush=True)
    json.dump(out, open("understand.json", "w"), indent=1)


if __name__ == "__main__":
    main()
