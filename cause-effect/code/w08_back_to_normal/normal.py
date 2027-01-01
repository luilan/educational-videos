"""python normal.py: after the worst comes better, without any medicine. Regression to the mean. Writes results.json.

1. Tea: 100,000 made-up people. Each has a usual level of feeling well (average 60 of 100 points, spread 8), and good and bad days around it (spread 10). On a bad day (under 40) they drink a tea. A week later we ask again.
   The tea does nothing (or, in a second world, really brings 5 points).
2. Shops: 200 made-up shops. Their sales are half skill, half luck of the year. The worst 20 get a coach, the best 20 get a prize. Neither does anything.
3. Real: bikes rented in Washington, 2011-2012. The worst and the best day of each month, and the day one week later.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[3] / "classic-ml" / "code"))
from data import bikes

BAD, N = 40, 100000


def days(g, n, usual, count=2):
    return usual[:, None] + g.normal(0, 10, (n, count))


if __name__ == "__main__":
    out, g = {}, np.random.default_rng(8)
    usual = g.normal(60, 8, N)
    a, b = days(g, N, usual).T
    bad, top = a < BAD, a > 80
    coin = g.random(N) < .5
    out["tea"] = {"share with a bad day": float(bad.mean()), "before": float(a[bad].mean()), "after": float(b[bad].mean()), "usual level of these people": float(usual[bad].mean()), "feel better": float((b[bad] > a[bad]).mean()),
                  "good day, before": float(a[top].mean()), "good day, after": float(b[top].mean()), "everybody": [float(a.mean()), float(b.mean())], "r": float(np.corrcoef(a, b)[0, 1])}
    for name, eff in (("tea does nothing", 0.0), ("tea brings 5", 5.0)):
        t, c = bad & coin, bad & ~coin
        B = b + eff * coin
        out[name] = {"tea: better by": float((B - a)[t].mean()), "no tea: better by": float((B - a)[c].mean()), "difference": float((B - a)[t].mean() - (B - a)[c].mean()), "people": int(bad.sum())}
    # how much comes back? It depends on the share of luck
    out["luck"] = {}
    for share in (0.0, 0.25, 0.5, 0.75, 1.0):
        u = g.normal(0, np.sqrt(1 - share), N)
        x, y = (u + g.normal(0, np.sqrt(share), N) for _ in range(2)) if share else (u, u)
        w = x < np.quantile(x, .1)
        out["luck"][share] = float(1 - y[w].mean() / x[w].mean())
    # shops: many towns, and the first one for the video
    R = []
    for k in range(5000):
        s = g.normal(0, 1, 200)
        y1, y2 = (100 + 10 * (s + g.normal(0, 1, 200)) for _ in range(2))
        o = np.argsort(y1)
        R.append([y1[o[:20]].mean(), y2[o[:20]].mean(), y1[o[-20:]].mean(), y2[o[-20:]].mean(), (y2[o[:20]] > y1[o[:20]]).mean(), (y2[o[-20:]] < y1[o[-20:]]).mean()])
    out["shops"] = dict(zip(("worst, year 1", "worst, year 2", "best, year 1", "best, year 2", "worst that get better", "best that get worse"), np.mean(R, 0).tolist()))
    g = np.random.default_rng(80)
    s = g.normal(0, 1, 200)
    out["one town"] = [(100 + 10 * (s + g.normal(0, 1, 200))).round(1).tolist() for _ in range(2)]
    # the 300 people on screen: the first ones of seed 81
    g = np.random.default_rng(81)
    u = g.normal(60, 8, 300)
    out["300 people"] = days(g, 300, u).round(1).tolist()
    # a few weeks of one person with a usual level of 60
    out["one person"] = (60 + np.random.default_rng(82).normal(0, 10, 40)).round(1).tolist()
    # bikes
    D = {}
    for h in bikes(sealed=True):
        D[h["day"]] = D.get(h["day"], 0) + h["bikes"]
    from datetime import timedelta
    W = []
    for y in (2011, 2012):
        for m in range(1, 13):
            M = [d for d in D if (d.year, d.month) == (y, m) and d + timedelta(7) in D]
            lo, hi = min(M, key=D.get), max(M, key=D.get)
            W.append([D[lo], D[lo + timedelta(7)], D[hi], D[hi + timedelta(7)], np.mean([D[d] for d in M])])
    W = np.array(W)
    out["bikes"] = {"worst day": float(W[:, 0].mean()), "a week after the worst": float(W[:, 1].mean()), "best day": float(W[:, 2].mean()), "a week after the best": float(W[:, 3].mean()), "average day": float(W[:, 4].mean()),
                    "months better after the worst": int((W[:, 1] > W[:, 0]).sum()), "months worse after the best": int((W[:, 3] < W[:, 2]).sum()), "months": len(W)}
    for k, v in out.items():
        if k not in ("one town", "300 people", "one person"):
            print(k, {a: np.round(b, 3) if not isinstance(b, int) else b for a, b in v.items()})
    P = np.array(out["300 people"])
    w = P[:, 0] < BAD
    print("300 people: bad", w.sum(), "better", (P[w, 1] > P[w, 0]).sum(), P[w].mean(0), "one person min", min(out["one person"]), np.argmin(out["one person"]))
    y1, y2 = np.array(out["one town"])
    o = np.argsort(y1)
    print("one town", y1[o[:20]].mean(), y2[o[:20]].mean(), y1[o[-20:]].mean(), y2[o[-20:]].mean(), (y2[o[:20]] > y1[o[:20]]).sum(), (y2[o[-20:]] < y1[o[-20:]]).sum())
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
