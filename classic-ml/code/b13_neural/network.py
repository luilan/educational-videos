"""python network.py [--test]: a small neural network from scratch, on both tables. Writes network.json with --test.

Bikes: the plain table (8 numbers), or the table where each hour of a workday and of a free day has its own column (episode 3). Bank: the columns of episode 5.
Two hidden layers, ReLU, Adam, squared error (bikes) or log loss (bank). Width, table and the number of passes are chosen on the trial part, as always.
The answer is the average of five networks with different random starts.
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1] / d) for d in ("", "b03_better_columns", "b05_yes_or_no", "b08_twenty_questions")]
from columns import TRIAL, hours_by_day, past, test
from logistic import B as BANK
from logistic import table as bank_table
from tree import table as plain

PASSES = (1, 2, 5, 10, 20, 30, 50, 75, 100, 150)
SEEDS = 5
WIDTHS = (32, 128)


def wide(rows):
    return np.array([hours_by_day(r) for r in rows], float), np.array([r["bikes"] for r in rows], float)


def train(job):
    """Returns the guesses for the new rows after each number of passes in PASSES."""
    A, a, B, width, seed, kind, most = job
    mean, std = A.mean(0), A.std(0) + 1e-9
    A, B = (A - mean) / std, (B - mean) / std
    center, scale = (a.mean(), a.std()) if kind == "number" else (0., 1.)
    y = ((a - center) / scale)[:, None]
    rng = np.random.default_rng(seed)
    sizes = (A.shape[1], width, width, 1)
    W = [rng.normal(size=(i, o)) * np.sqrt(2 / i) for i, o in zip(sizes, sizes[1:])]
    b = [np.zeros(o) for o in sizes[1:]]
    if kind == "yes":
        b[-1][:] = np.log(a.mean() / (1 - a.mean()))
    P = W + b
    m, v = [np.zeros_like(p) for p in P], [np.zeros_like(p) for p in P]

    def forward(X):
        h1 = np.maximum(X @ W[0] + b[0], 0)
        h2 = np.maximum(h1 @ W[1] + b[1], 0)
        z = h2 @ W[2] + b[2]
        return h1, h2, 1 / (1 + np.exp(-z)) if kind == "yes" else z

    out, step = {}, 0
    for e in range(1, most + 1):
        o = rng.permutation(len(A))
        for i in range(0, len(o) - 127, 128):
            X, t = A[o[i:i + 128]], y[o[i:i + 128]]
            h1, h2, p = forward(X)
            d3 = (p - t) / len(X)                         # the same slope as in episodes 2 and 5: guess - truth
            d2 = (d3 @ W[2].T) * (h2 > 0)
            d1 = (d2 @ W[1].T) * (h1 > 0)
            G = [X.T @ d1, h1.T @ d2, h2.T @ d3, d1.sum(0), d2.sum(0), d3.sum(0)]
            step += 1
            for p_, g, m_, v_ in zip(P, G, m, v):
                m_ += .1 * (g - m_)
                v_ += .001 * (g * g - v_)
                p_ -= .001 * (m_ / (1 - .9 ** step)) / (np.sqrt(v_ / (1 - .999 ** step)) + 1e-8)
        if e in PASSES:
            q = forward(B)[2][:, 0]
            out[e] = np.maximum(q * scale + center, 0) if kind == "number" else q
    return out


def auc(p, y):
    """How often does a customer who says yes get a higher guess than one who says no?"""
    s = np.sort(p[y == 0])
    return float((np.searchsorted(s, p[y == 1]) + np.searchsorted(s, p[y == 1], "right")).mean() / 2 / len(s))


ERR = lambda p, y: float(np.abs(p - y).mean())

if __name__ == "__main__":
    pool = Pool(6)
    old, new = [r for r in past if r["day"] < TRIAL], [r for r in past if r["day"] >= TRIAL]
    out = {"bikes trial": {}, "bank trial": {}}
    for name, f in (("plain table", plain), ("a column for each hour", wide)):
        (A, a), (B, b) = f(old), f(new)
        for w in WIDTHS:
            R = pool.map(train, [(A, a, B, w, s, "number", PASSES[-1]) for s in range(SEEDS)])
            c = {e: ERR(np.mean([r[e] for r in R], 0), b) for e in PASSES}
            out["bikes trial"][f"{name}, {w}"] = c
            print("bikes", name, w, {k: round(v, 1) for k, v in c.items()}, flush=True)
    n = len(BANK)
    cut, tr = int(.8 * n), int(.64 * n)                      # the last fifth is the test (episode 5); the fifth before it is the trial part
    (A, a), (B, b) = bank_table(BANK[:tr]), bank_table(BANK[tr:cut])
    for w in WIDTHS:
        R = pool.map(train, [(A, a, B, w, s, "yes", 50) for s in range(SEEDS)])
        c = {e: auc(np.mean([r[e] for r in R], 0), b) for e in PASSES if e <= 50}
        out["bank trial"][w] = c
        print("bank", w, {k: round(v, 3) for k, v in c.items()}, flush=True)
    if "--test" in sys.argv:
        name, e = min(((k, e) for k, c in out["bikes trial"].items() for e in c), key=lambda j: out["bikes trial"][j[0]][j[1]])
        f, w = plain if name.startswith("plain") else wide, int(name.split(", ")[1])
        (A, a), (B, b) = f(past), f(test)
        t = time.time()
        p = np.mean([r[e] for r in pool.map(train, [(A, a, B, w, s, "number", e) for s in range(SEEDS)])], 0)
        out["bikes"] = {"table": name, "passes": e, "seconds": time.time() - t, "error": ERR(p, b), "guesses": p.tolist()}
        w, e = max(((w, e) for w, c in out["bank trial"].items() for e in c), key=lambda j: out["bank trial"][j[0]][j[1]])
        (A, a), (B, b) = bank_table(BANK[:cut]), bank_table(BANK[cut:])
        t = time.time()
        p = np.mean([r[e] for r in pool.map(train, [(A, a, B, w, s, "yes", e) for s in range(SEEDS)])], 0)
        out["bank"] = {"width": w, "passes": e, "seconds": time.time() - t, "auc": auc(p, b), "guesses": p.tolist()}
        print({k: {i: j for i, j in out[k].items() if i != "guesses"} for k in ("bikes", "bank")})
        Path(__file__).with_name("network.json").write_text(json.dumps(out))
