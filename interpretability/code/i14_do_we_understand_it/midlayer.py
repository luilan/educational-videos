"""Episode 14, part 2: where is the carry used? Tests at "=", after layer 2's attention has read the digit positions and
before layer 2's MLP computes the first answer digit (and, for comparison, after layer 1, where understand.py's
interchange failed):
  steering   add +/- alpha * (mean activation of carry sums - mean of no-carry sums, training sums) so that each test
             sum (20-89) should get the opposite carry: does its first answer digit move by exactly one?
             Control: random directions of the same length (20 draws).
  interchange  copy the carry subspace found by iterative probing from a sum with the opposite carry (as in
             understand.py), k = 1..8 directions.

    python midlayer.py      # ~1 min on a CPU → midlayer.json
"""
import json
import random

import torch
import torch.nn.functional as F

from adder import HEADS, Q_LEN, Adder, split
from understand import probe_dir, resid1, rows_of

D_HEAD = 64 // HEADS


def attn_part(b, x):
    B, T, _ = x.shape
    q, k, v = b.qkv(b.ln1(x)).view(B, T, 3, HEADS, D_HEAD).permute(2, 0, 3, 1, 4)
    att = ((q @ k.transpose(-1, -2)) / D_HEAD ** 0.5).masked_fill(b.mask[:T, :T], float("-inf")).softmax(-1)
    return x + b.proj((att @ v).transpose(1, 2).reshape(B, T, -1))


def mlp_part(b, x):
    return x + b.out(F.gelu(b.fc(b.ln2(x))))


def main():
    torch.manual_seed(0)
    torch.set_num_threads(4)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    train, test = split()
    carry = lambda a, b: (a % 10 + b % 10) >= 10

    def mid(qs):
        with torch.no_grad():
            _, x1 = resid1(m, rows_of(qs))
            return attn_part(m.blocks[1], x1)
    xtr = mid(train)[:, Q_LEN - 1]
    ytr = torch.tensor([carry(a, b) for a, b in train]).float()
    xte = mid(test)[:, Q_LEN - 1]
    yte = torch.tensor([carry(a, b) for a, b in test]).float()
    mu = xtr.mean(0)
    dirs, P, probe_acc = [], torch.eye(64), []
    for k in range(8):
        w = probe_dir((xtr - mu) @ P, ytr)
        with torch.no_grad():
            probe_acc.append(((((xte - mu) @ P @ w) > 0).float() == yte).float().mean().item())
        u = P @ w
        for d in dirs:
            u = u - (u @ d) * d
        u = u / u.norm()
        dirs.append(u)
        P = P @ (torch.eye(64) - torch.outer(u, u))
    rng = random.Random(0)
    pairs = []
    for a, b in test:
        if not (20 <= a + b < 90):
            continue
        for _ in range(50):
            a2, b2 = (a // 10) * 10 + rng.randrange(10), (b // 10) * 10 + rng.randrange(10)
            if carry(a2, b2) != carry(a, b):
                pairs.append(((a, b), (a2, b2)))
                break
    base_q, src_q = [p[0] for p in pairs], [p[1] for p in pairs]
    same = torch.tensor([(a + b) // 10 for a, b in base_q])
    want = same + torch.tensor([-1 if carry(a, b) else 1 for a, b in base_q])
    xb, xs = mid(base_q), mid(src_q)

    def run(Q):
        x = xb.clone()
        x[:, Q_LEN - 1] += (xs[:, Q_LEN - 1] - xb[:, Q_LEN - 1]) @ Q @ Q.T
        with torch.no_grad():
            f = m.head(m.ln(mlp_part(m.blocks[1], x)))[:, Q_LEN - 1].argmax(-1)
        return (f == want).float().mean().item(), (f == same).float().mean().item()
    out = {"pairs": len(pairs), "probe_accuracy_by_k": probe_acc, "by_k": []}
    for k in range(1, 9):
        Q = torch.stack(dirs[:k], 1)
        mv, un = run(Q)
        rnd = [run(torch.linalg.qr(torch.randn(64, k, generator=torch.Generator().manual_seed(d)))[0])[0] for d in range(20)]
        out["by_k"].append({"k": k, "moved": mv, "unchanged": un, "random_moved_mean": sum(rnd) / len(rnd), "random_moved_max": max(rnd)})
        print("k", k, "probe", round(probe_acc[k - 1], 3), "moved", round(mv, 3), "unchanged", round(un, 3), "random", round(sum(rnd) / len(rnd), 3), round(max(rnd), 3), flush=True)
    out["whole_stream"] = dict(zip(("moved", "unchanged"), run(torch.eye(64))))
    print("whole", out["whole_stream"], flush=True)

    # steering with the mean difference, after layer 2's attention and after layer 1
    base = [(a, b) for a, b in test if 20 <= a + b < 90]
    same_b = torch.tensor([(a + b) // 10 for a, b in base])
    sign = torch.tensor([-1.0 if carry(a, b) else 1.0 for a, b in base])
    want_b = same_b + sign.long()
    with torch.no_grad():
        _, x1tr = resid1(m, rows_of(train))
        _, x1b = resid1(m, rows_of(base))
    ctr = torch.tensor([carry(a, b) for a, b in train])
    xmid_b = mid(base)
    out["steer"] = {"sums": len(base)}
    for where, xtrain, xbase in (("after layer 2 attention", xtr, xmid_b), ("after layer 1", x1tr[:, Q_LEN - 1], x1b)):
        dvec = xtrain[ctr].mean(0) - xtrain[~ctr].mean(0)

        def steer(vec, alpha):
            if where == "after layer 1":
                x = xbase.clone()
                x[:, Q_LEN - 1] += alpha * sign[:, None] * vec
                with torch.no_grad():
                    f = m.head(m.ln(m.blocks[1](x)))[:, Q_LEN - 1].argmax(-1)
            else:
                x = xbase.clone()
                x[:, Q_LEN - 1] += alpha * sign[:, None] * vec
                with torch.no_grad():
                    f = m.head(m.ln(mlp_part(m.blocks[1], x)))[:, Q_LEN - 1].argmax(-1)
            return (f == want_b).float().mean().item(), (f == same_b).float().mean().item()
        rows = []
        for alpha in (0.5, 1.0, 1.5, 2.0):
            mv, un = steer(dvec, alpha)
            rnd = []
            for d in range(20):
                r = torch.randn(64, generator=torch.Generator().manual_seed(d))
                rnd.append(steer(r / r.norm() * dvec.norm(), alpha))
            rows.append({"alpha": alpha, "moved": mv, "unchanged": un, "random_moved_mean": sum(x[0] for x in rnd) / 20,
                         "random_unchanged_mean": sum(x[1] for x in rnd) / 20})
            print(where, alpha, rows[-1], flush=True)
        out["steer"][where] = {"norm": dvec.norm().item(), "activation_norm": xbase[:, Q_LEN - 1].norm(dim=1).mean().item(), "by_alpha": rows}
    json.dump(out, open("midlayer.json", "w"), indent=1)


if __name__ == "__main__":
    main()
