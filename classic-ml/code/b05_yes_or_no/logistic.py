"""python logistic.py: logistic regression from scratch on the bank table. Writes results.json.

The guess is a probability: p = 1 / (1 + exp(-(columns x weights))). The weights make the real answers as likely as possible (the smallest log loss).
Two tests for one model. It learns from three quarters of the first 80% of the customers (in the order of the calls, picked at random).
  same time  the other quarter of them: new customers, but from the same months
  later      the last 20% of the customers, as in real use
The columns are only what the bank knows before the call. No length of the call (episode 4).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import bank

B = bank()
n = len(B)
cut = int(.8 * n)
mix = np.random.default_rng(0).permutation(cut)
PARTS = {"learn": [B[i] for i in mix[:3 * cut // 4]], "same time": [B[i] for i in mix[3 * cut // 4:]], "later": B[cut:]}
JOBS, RES, EDU, CON = (sorted({r[k] for r in B}) for k in ("job", "earlier result", "education", "contact"))


def customer(r):
    one = lambda v, vs: [float(v == x) for x in vs]
    return [1.0, r["age"] / 100, np.log1p(max(r["balance"], 0)) / 10, r["balance"] < 0, r["housing"], r["loan"], r["default"], min(r["earlier calls"], 5) / 5] + \
        one(r["job"], JOBS) + one(r["earlier result"], RES) + one(r["education"], EDU) + one(r["contact"], CON) + one(r["marital"], ("single", "married", "divorced"))


def table(rows):
    return np.array([customer(r) for r in rows], float), np.array([r["yes"] for r in rows], float)


def squash(z):
    """Any number becomes a number between 0 and 1."""
    return 1 / (1 + np.exp(-z))


def log_loss(p, y):
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def learn(X, y, steps=4000, rate=2.0, ridge=1e-5):
    """Gradient descent. The slope is simple: columns x (guess - truth)."""
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w -= rate * (X.T @ (squash(X @ w) - y) / len(y) + ridge * w)
    return w


EDGES = (0, .03, .06, .1, .2, .4, 1)


def groups(p, y):
    """Customers with about the same probability: what did we say, and how many really said yes?"""
    out = []
    for a, b in zip(EDGES, EDGES[1:]):
        m = (p >= a) & (p < b)
        if m.sum():
            out.append({"from": a, "to": b, "customers": int(m.sum()), "guess": float(p[m].mean()), "really": float(y[m].mean())})
    return out


if __name__ == "__main__":
    share = [float(np.mean([r["yes"] for r in B[i * n // 20:(i + 1) * n // 20]])) for i in range(20)]
    out = {"share of yes, each 5% of the customers": share, "tests": {}}
    print("share of yes:", [round(100 * v, 1) for v in share])
    X, y = table(PARTS["learn"])
    w = learn(X, y)
    line = np.linalg.solve(X.T @ X + 1e-3 * np.eye(X.shape[1]), X.T @ y)          # episode 2: the best straight line for 0 and 1
    for name, rows in PARTS.items():
        T, t = table(rows)
        p, l = squash(T @ w), T @ line
        o, first = np.argsort(-p), len(t) // 10
        d = out["tests"][name] = {"customers": len(t), "yes": t.mean(), "average guess": p.mean(), "log loss": log_loss(p, t), "log loss of one number": log_loss(np.full(len(t), y.mean()), t),
                                  "line below 0": int((l < 0).sum()), "line smallest": l.min(), "line largest": l.max(), "smallest": p.min(), "largest": p.max(), "groups": groups(p, t),
                                  "first 10%": first, "yes among them": int(t[o[:first]].sum()), "yes by chance": t.mean() * first, "yes among them, line": int(t[np.argsort(-l)[:first]].sum())}
        # the same ranking, but all odds multiplied by one number, so that the average is right (only possible when you know the new share of yes)
        lo, hi = -5., 5.
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if squash(T @ w + mid).mean() < t.mean() else (lo, mid)
        q = squash(T @ w + lo)
        d["shifted"] = {"log loss": log_loss(q, t), "groups": groups(q, t)}
        print("\n" + name, {k: (round(float(v), 4) if not isinstance(v, (list, dict)) else "") for k, v in d.items()})
        for g in d["groups"]:
            print("  ", {k: round(v, 3) for k, v in g.items()})
        print("   shifted:", round(d["shifted"]["log loss"], 4), [(g["customers"], round(g["guess"], 2), round(g["really"], 2)) for g in d["shifted"]["groups"]])
    names = ["constant", "age", "balance", "minus", "housing", "loan", "default", "earlier calls"] + JOBS + ["earlier " + r for r in RES] + EDU + CON + ["single", "married", "divorced"]
    out["weights"] = dict(zip(names, w.tolist()))
    print({k: round(float(v), 2) for k, v in out["weights"].items()})
    T, t = table(PARTS["same time"])
    p = squash(T @ w)
    o = np.argsort(-p)
    out["examples"] = [{**{k: PARTS["same time"][i][k] for k in ("age", "job", "housing", "loan", "earlier result", "balance", "yes")}, "guess": float(p[i])} for i in (*o[5:200:20], *o[3000:3003], *o[-300::60])]
    for e in out["examples"]:
        print(e)
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1, default=float))
