"""Which version should a self-improving model keep: the best one now, or the one that will learn the most?

A tiny transformer adds two numbers with 1 to 5 digits. It improves by itself: it samples answers, a checker keeps the right ones, and it
trains on those. From one checkpoint we make five versions (five ways to practise for a few steps). Then every version continues in the
same way, each on its own checked answers.   python loop.py WORLDS FIRST_SEED OUT.json [PROCESSES]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import torch
import torch.nn as nn
import torch.nn.functional as F

L = 5                                   # up to 5 digits
CH = "0123456789+= "
Q = 2 * L + 2                           # "   12+    7="
A = L + 1                               # the sum, last digit first
WARM = dict(steps=700, mix=(.45, .35, .15, .04, .01))     # the first training: mostly short sums
BUILD, ROUNDS, POOL, STEPS, LR = 12, 24, 1024, 12, 1e-3
MARKS = (1, 2, 4, 8, 16, 24)              # test after these rounds
VERSIONS = {"default": {}, "easy": {"mix": (.5, .5, 0, 0, 0)}, "edge": {"mix": (0, .1, .45, .45, 0)},
            "fast": {"lr": 2}, "varied": {"temp": 1.5}}


class Net(nn.Module):
    def __init__(self, d=64, n=2):
        super().__init__()
        self.tok, self.pos = nn.Embedding(len(CH), d), nn.Parameter(torch.randn(Q + A, d) * .02)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(d, 4, 4 * d, 0., "gelu", batch_first=True, norm_first=True) for _ in range(n))
        self.out = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 10))

    def forward(self, x):
        T = x.shape[1]
        h = self.tok(x) + self.pos[:T]
        m = torch.triu(torch.full((T, T), float("-inf")), 1)
        for b in self.blocks:
            h = b(h, src_mask=m)
        return self.out(h[:, Q - 1:])


def problems(n, mix, g):
    """n sums; the mix gives the share of each number of digits. Returns questions, right answers, digits."""
    k = torch.multinomial(torch.tensor(mix, dtype=torch.float), n, True, generator=g) + 1
    hi, lo = 10 ** k, torch.where(k > 1, 10 ** (k - 1), 0)
    a, b = [(lo + (torch.rand(n, generator=g, dtype=torch.double) * (hi - lo)).long()) for _ in range(2)]
    def digits(v, w):
        return torch.stack([(v // 10 ** i) % 10 for i in range(w)], 1)
    def show(v):
        d = digits(v, L).flip(1)
        return torch.where(torch.arange(L) < (L - k)[:, None], 12, d)
    one = torch.ones(n, 1, dtype=torch.long)
    return torch.cat([show(a), 10 * one, show(b), 11 * one], 1), digits(a + b, A), k


@torch.no_grad()
def answer(net, q, temp=0., g=None):
    x = q
    for _ in range(A):
        z = net(x)[:, -1]
        t = torch.multinomial(F.softmax(z / temp, -1), 1, generator=g) if temp else z.argmax(-1, keepdim=True)
        x = torch.cat([x, t], 1)
    return x[:, Q:]


EVEN = (.2,) * 5


def test(net, n=2000, seed=999):
    """Share of right answers, and the share for each number of digits, on fixed new sums."""
    q, y, k = problems(n, EVEN, torch.Generator().manual_seed(seed))
    ok = (answer(net, q) == y).all(1)
    return ok.float().mean().item(), [ok[k == i].float().mean().item() for i in range(1, L + 1)]


def pool(net, g, mix=EVEN, temp=1., n=POOL):
    """Ask n sums once and keep the right answers."""
    q, y, k = problems(n, mix, g)
    ok = (answer(net, q, temp, g) == y).all(1)
    return q[ok], y[ok], k[ok]


def train(net, opt, data, steps, g, lr=LR, batch=128):
    q, y = data[:2]
    for p in opt.param_groups:
        p["lr"] = lr
    for _ in range(steps if len(q) else 0):
        i = torch.randint(len(q), (batch,), generator=g)
        loss = F.cross_entropy(net(torch.cat([q[i], y[i, :-1]], 1)).reshape(-1, 10), y[i].reshape(-1))
        opt.zero_grad(); loss.backward(); opt.step()


def copy(net, opt):
    n = Net(); n.load_state_dict(net.state_dict())
    o = torch.optim.Adam(n.parameters(), LR); o.load_state_dict(opt.state_dict())
    return n, o


def go_on(net, opt, seed, rounds=ROUNDS, shared=None):
    """Continue: every round, new checked answers (its own, or `shared`, made by the default version), then training."""
    net, opt = copy(net, opt)
    g = torch.Generator().manual_seed(seed)
    curve = []
    for r in range(rounds):
        data = shared[r] if shared else pool(net, g)
        train(net, opt, data, STEPS, g)
        if r + 1 in MARKS:
            curve.append(test(net, 4000 if r + 1 == rounds else 1000))
    return [c[0] for c in curve], curve[-1][1]


def world(seed):
    torch.set_num_threads(1)
    torch.manual_seed(seed)
    g = torch.Generator().manual_seed(seed)
    net = Net(); opt = torch.optim.Adam(net.parameters(), LR)
    for _ in range(WARM["steps"]):
        q, y, _ = problems(128, WARM["mix"], g)
        train(net, opt, (q, y), 1, g)
    out = {"seed": seed, "start": test(net), "versions": {}}
    made = {}
    for name, v in VERSIONS.items():
        n, o = copy(net, opt)
        gv = torch.Generator().manual_seed(seed * 100 + 1)
        train(n, o, pool(n, gv, v.get("mix", EVEN), v.get("temp", 1.)), BUILD, gv, LR * v.get("lr", 1))
        made[name] = (n, o)
    # the shared material: what the default version makes while it continues
    n, o = copy(*made["default"]); gs = torch.Generator().manual_seed(seed * 100 + 7); shared = []
    for r in range(ROUNDS):
        shared.append(pool(n, gs)); train(n, o, shared[-1], STEPS, gs)
    for name, (n, o) in made.items():
        q, y, k = pool(n, torch.Generator().manual_seed(seed * 100 + 9))
        out["versions"][name] = {
            "now": test(n, seed=5), "now again": test(n, 4000)[0],                # what a chooser sees; and a second, separate test
            "kept": [int((k == i).sum()) for i in range(1, L + 1)],
            "shared": go_on(n, o, seed * 100 + 20, shared=shared)[0],
            "own": [go_on(n, o, seed * 100 + 30 + i) for i in range(3)]}          # three independent continuations
    return out


if __name__ == "__main__":
    W, S, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    with ProcessPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 10) as ex:
        res = []
        for r in ex.map(world, range(S, S + W)):
            res.append(r); json.dump(res, open(OUT, "w"))
            print(r["seed"], round(r["start"][0], 3), {k: (round(v["now"][0], 3), round(sum(c[0][-1] for c in v["own"]) / 3, 3)) for k, v in r["versions"].items()}, flush=True)
