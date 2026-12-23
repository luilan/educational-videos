"""Which version should a self-improving model keep: the best one now, or the one that will learn the most?

A tiny transformer adds a list of 2 to 9 digits (only the last digit of the sum counts). It may answer at once ("quick") or write every
running total first ("steps"). It improves by itself: it samples answers, a checker keeps those with the right result, and it trains on them.
From one checkpoint we make versions that practise differently for a few steps. Then all continue in the same way, each on its own
checked answers.      python loop.py WORLDS FIRST_SEED OUT.json [PROCESSES]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import torch
import torch.nn as nn
import torch.nn.functional as F

N = 9                                                       # longest list
PAD, EQ, QUICK, STEPS_ = 10, 11, 12, 13                     # tokens 0-9 are digits
WARM = dict(steps=1500, lengths=(.35, .3, .2, .1, .05, 0, 0, 0), steps_share=.1)     # first training: short lists, mostly quick answers
BUILD, ROUNDS, POOL, STEPS, LR = 32, 96, 1024, 24, 5e-4
MARKS = (1, 4, 8, 16, 32, 48, 64, 80, 96)
VERSIONS = {"default": {}, "quick": {"way": QUICK}, "steps": {"way": STEPS_}}
EVEN = (.125,) * 8


class Net(nn.Module):
    def __init__(self, d=64, n=2):
        super().__init__()
        self.tok, self.pos = nn.Embedding(14, d), nn.Parameter(torch.randn(2 * N + 2, d) * .02)
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(d, 4, 4 * d, 0., "gelu", batch_first=True, norm_first=True) for _ in range(n))
        self.out = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 14))

    def forward(self, x):
        T = x.shape[1]
        h = self.tok(x) + self.pos[:T]
        m = torch.triu(torch.full((T, T), float("-inf")), 1)
        for b in self.blocks:
            h = b(h, src_mask=m)
        return self.out(h[:, N:])


def problems(n, lengths, g):
    """n lists. Returns the questions, the right results and the lengths."""
    k = torch.multinomial(torch.tensor(lengths, dtype=torch.float), n, True, generator=g) + 2
    x = torch.randint(10, (n, N), generator=g)
    x[torch.arange(N) >= k[:, None]] = PAD
    return torch.cat([x, torch.full((n, 1), EQ)], 1), x.masked_fill(x == PAD, 0).sum(1) % 10, k


def written(q, k, steps):
    """The perfect answer in each way, for the first training only."""
    x = q[:, :N]
    run = x.masked_fill(x == PAD, 0).cumsum(1) % 10
    out = torch.full((len(q), N + 1), PAD)
    out[:, 0] = torch.where(steps, STEPS_, QUICK)
    out[:, 1:] = torch.where(steps[:, None] & (torch.arange(N) < k[:, None]), run, PAD)
    out[:, 1] = torch.where(steps, out[:, 1], run[:, -1])
    return out


@torch.no_grad()
def answer(net, q, temp=0., g=None, way=None):
    x = q
    for i in range(N + 1):
        if i == 0 and way is not None:
            t = torch.full((len(q), 1), way)
        else:
            z = net(x)[:, -1]
            t = torch.multinomial(F.softmax(z / temp, -1), 1, generator=g) if temp else z.argmax(-1, keepdim=True)
        x = torch.cat([x, t], 1)
    return x[:, N + 1:]


def right(a, y):
    """The checker looks only at the result: the last digit that was written."""
    d = a[:, 1:] < 10
    last = torch.where(d.any(1), N - 1 - d.flip(1).int().argmax(1), 0)
    return d.any(1) & (a[:, 1:].gather(1, last[:, None])[:, 0] == y)


def test(net, n=2000, seed=999):
    """Right answers, the same for each length, and the share of answers with steps."""
    q, y, k = problems(n, EVEN, torch.Generator().manual_seed(seed))
    a = answer(net, q)
    ok = right(a, y).float()
    return ok.mean().item(), [ok[k == i].mean().item() for i in range(2, N + 1)], (a[:, 0] == STEPS_).float().mean().item()


def pool(net, g, lengths=EVEN, way=None, n=POOL):
    q, y, k = problems(n, lengths, g)
    a = answer(net, q, 1., g, way)
    ok = right(a, y)
    return q[ok], a[ok], k[ok]


def train(net, opt, data, steps, g, lr=LR, batch=128):
    q, a = data[:2]
    for p in opt.param_groups:
        p["lr"] = lr
    for _ in range(steps if len(q) else 0):
        i = torch.randint(len(q), (batch,), generator=g)
        loss = F.cross_entropy(net(torch.cat([q[i], a[i, :-1]], 1)).reshape(-1, 14), a[i].reshape(-1))
        opt.zero_grad(); loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.)
        opt.step()


def copy(net, opt):
    n = Net(); n.load_state_dict(net.state_dict())
    o = torch.optim.Adam(n.parameters(), LR); o.load_state_dict(opt.state_dict())
    return n, o


def go_on(net, opt, seed, shared=None):
    """Continue: every round, new checked answers (its own, or `shared`, made by the default version), then training."""
    net, opt = copy(net, opt)
    g = torch.Generator().manual_seed(seed)
    curve = []
    for r in range(ROUNDS):
        train(net, opt, shared[r] if shared else pool(net, g), STEPS, g)
        if r + 1 in MARKS:
            curve.append(test(net, 4000 if r + 1 == ROUNDS else 1000))
    return {"curve": [c[0] for c in curve], "steps": [c[2] for c in curve], "by length": curve[-1][1]}


def world(seed):
    torch.set_num_threads(1)
    torch.manual_seed(seed)
    g = torch.Generator().manual_seed(seed)
    net = Net(); opt = torch.optim.Adam(net.parameters(), LR)
    for i in range(WARM["steps"]):
        q, y, k = problems(128, WARM["lengths"], g)
        train(net, opt, (q, written(q, k, torch.rand(128, generator=g) < WARM["steps_share"])), 1, g, 1e-3)
    out = {"seed": seed, "start": test(net), "versions": {}}
    made = {}
    for name, v in VERSIONS.items():
        n, o = copy(net, opt)
        gv = torch.Generator().manual_seed(seed * 100 + 1)
        train(n, o, pool(n, gv, v.get("lengths", EVEN), v.get("way")), BUILD, gv, LR * v.get("lr", 1))
        made[name] = (n, o)
    n, o = copy(*made["default"]); gs = torch.Generator().manual_seed(seed * 100 + 7); shared = []
    for r in range(ROUNDS):
        shared.append(pool(n, gs)); train(n, o, shared[-1], STEPS, gs)
    for name, (n, o) in made.items():
        out["versions"][name] = {
            "now": test(n, seed=5),                                      # what a chooser sees: a separate test
            "shared": go_on(n, o, seed * 100 + 20, shared),
            "own": [go_on(n, o, seed * 100 + 30 + i) for i in range(3)]}      # three independent continuations
    return out


if __name__ == "__main__":
    W, S, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    with ProcessPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 10) as ex:
        res = []
        for r in ex.map(world, range(S, S + W)):
            res.append(r); json.dump(res, open(OUT, "w"))
            print(r["seed"], round(r["start"][0], 3), {k: (round(v["now"][0], 3), round(v["now"][2], 2), [round(c["curve"][-1], 2) for c in v["own"]],
                                                          "shared", round(v["shared"]["curve"][-1], 2)) for k, v in r["versions"].items()}, flush=True)
