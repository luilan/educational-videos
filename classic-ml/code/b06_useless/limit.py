"""python limit.py: "always no" against a real method, and where to put the limit. Writes results.json.

The logistic regression of episode 5 on all 45,211 customers of the bank. Each customer gets a guess from a model that never saw them: we split the customers into five
parts at random, and learn five times from the other four. The money is our own example, not the bank's: a call costs 5 euros, a yes brings 50.
A second test learns from the first 80% and guesses the last 20%, as in real use.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parents[1] / "b05_yes_or_no")]
from logistic import B, learn, squash, table

COST, GAIN = 5, 50
LIMITS = [i / 100 for i in range(0, 101)]


def count(p, y, limit):
    """Call everybody whose guess is at least the limit."""
    call = p >= limit
    calls, hits = int(call.sum()), int((call & (y == 1)).sum())
    return {"limit": limit, "calls": calls, "hits": hits, "false alarms": calls - hits, "missed": int(y.sum()) - hits, "right": float((call == (y == 1)).mean()),
            "hits of all yes": hits / float(y.sum()), "hits of all calls": hits / calls if calls else None, "money": GAIN * hits - COST * calls}


def report(name, p, y):
    rows = [count(p, y, t) for t in LIMITS]
    best = max(rows, key=lambda r: r["money"])
    right = max(rows, key=lambda r: r["right"])
    print(f"\n{name}: {len(y)} customers, {int(y.sum())} yes; always no is right for {1 - y.mean():.4f}")
    for t in (0, .05, .08, .1, .12, .15, .2, .3, .4, .5, .6):
        print({k: round(v, 3) if v is not None else v for k, v in rows[round(100 * t)].items()})
    print("most money:", best["limit"], best["money"], "| most often right:", right["limit"], round(right["right"], 4))
    return {"customers": len(y), "yes": int(y.sum()), "always no is right": float(1 - y.mean()), "limits": rows, "best limit for money": best["limit"], "best limit for right": right["limit"]}


if __name__ == "__main__":
    X, y = table(B)
    n = len(y)
    part = np.random.default_rng(0).permutation(n) % 5
    p = np.zeros(n)
    for k in range(5):
        p[part == k] = squash(X[part == k] @ learn(X[part != k], y[part != k]))
    out = {"cost of a call": COST, "a yes brings": GAIN, "all": report("all", p, y)}
    # is 10% better than 50%, 5% and 20%? Resample blocks of 1,000 customers in the order of the calls.
    money = lambda t: (p >= t) * (GAIN * y - COST)
    blocks = np.array_split(np.arange(n), 45)
    rng = np.random.default_rng(1)
    picks = rng.integers(0, 45, (4000, 45))
    out["10% earns more than"] = {}
    for t in (0, .05, .2, .5):
        d = np.array([(money(.1) - money(t))[b].sum() for b in blocks])
        out["10% earns more than"][str(t)] = [float(d.sum()), *np.percentile(d[picks].sum(1), [2.5, 97.5]).tolist()]
    print(out["10% earns more than"])
    a, b = p[y == 1], np.sort(p[y == 0])
    out["a yes ranks above a no"] = float(np.searchsorted(b, a).mean() / len(b))
    print("a yes ranks above a no:", out["a yes ranks above a no"])
    cut = int(.8 * n)
    out["later"] = report("later", squash(X[cut:] @ learn(X[:cut], y[:cut])), y[cut:])
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
