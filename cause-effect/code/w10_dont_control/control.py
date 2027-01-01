"""python control.py: which columns should be held equal, and which ones shouldn't? Writes results.json.

1. Two dice: they know nothing about each other, until you only look at throws with the same sum (or a high sum).
2. A school with an entrance exam: talent and hard work are independent in the town. The school takes the 20% with the highest sum.
3. A language course in a toy world. The truth: the course brings 10 points in the test, 8 of them because people learn more words, 2 directly.
     drive  -> course, words, test          (came before: a confounder)
     course -> words -> test                (a middle step)
     course -> club <- test                 (a common result: people from the course are invited, and so are people with a good test)
   We estimate the effect with a straight line, with different columns in the table. 1,000 worlds with 2,000 people each.
4. The exception: a column from before that is a common result of two hidden things (one moves the course, one moves the test).
"""
import json
from itertools import combinations
from pathlib import Path

import numpy as np

TRUTH = 10
COLS = ("drive", "words", "club")


def world(g, n=2000, coin=False):
    drive = g.normal(0, 1, n)
    course = (g.random(n) < 0.5) if coin else (drive + g.normal(0, 1, n) > 0)
    course = course.astype(float)
    words = 40 + 8 * course + 4 * drive + g.normal(0, 5, n)
    test = 10 + words + 2 * course + 3 * drive + g.normal(0, 6, n)
    club = (6 * course + test + g.normal(0, 5, n) > 62).astype(float)
    return dict(drive=drive, course=course, words=words, test=test, club=club)


def fit(w, cols, x="course", y="test"):
    """Effect of the course in points, with these columns held equal; and the share of the test's ups and downs that the line explains."""
    X = np.column_stack([np.ones(len(w[y])), w[x]] + [w[c] for c in cols])
    b, *_ = np.linalg.lstsq(X, w[y], rcond=None)
    return float(b[1]), float(1 - (w[y] - X @ b).var() / w[y].var())


if __name__ == "__main__":
    out = {}
    g = np.random.default_rng(10)
    a, b = g.integers(1, 7, 600000), g.integers(1, 7, 600000)
    c = lambda m: float(np.corrcoef(a[m], b[m])[0, 1])
    out["dice"] = {"all": c(a > 0), "sum 9 or more": c(a + b >= 9), "sum is 7": c(a + b == 7), "first is 6, sum 9+: second": float(b[(a == 6) & (a + b >= 9)].mean()), "first is 3, sum 9+: second": float(b[(a == 3) & (a + b >= 9)].mean())}

    def school(g, n):
        t, w = g.normal(0, 1, n), g.normal(0, 1, n)
        return t, w, t + w > np.quantile(t + w, 0.8)
    R = []
    for _ in range(1000):
        t, w, s = school(g, 2000)
        hi = t > np.median(t[s])
        R.append([np.corrcoef(t, w)[0, 1], np.corrcoef(t[s], w[s])[0, 1], (w[t > np.median(t)]).mean() - w[t <= np.median(t)].mean(), w[s & hi].mean() - w[s & ~hi].mean()])
    out["school"] = dict(zip(("town", "in the school", "town: work, talented minus others", "school: work, talented minus others"), np.mean(R, 0).tolist()))
    t, w, s = school(np.random.default_rng(100), 400)
    out["400 on screen"] = {"talent": t.round(3).tolist(), "work": w.round(3).tolist(), "in": s.tolist(), "r town": float(np.corrcoef(t, w)[0, 1]), "r school": float(np.corrcoef(t[s], w[s])[0, 1]), "n in": int(s.sum())}

    sets = [c for k in range(4) for c in combinations(COLS, k)]
    E = {s: [] for s in sets}
    coin = {s: [] for s in sets}
    for _ in range(1000):
        w, wc = world(g), world(g, coin=True)
        for s in sets:
            E[s].append(fit(w, s))
            coin[s].append(fit(wc, s))
    out["course"] = {"+".join(s) or "nothing": {"effect": float(np.mean(E[s], 0)[0]), "low": float(np.quantile(np.array(E[s])[:, 0], .025)), "high": float(np.quantile(np.array(E[s])[:, 0], .975)), "explained": float(np.mean(E[s], 0)[1]), "effect with a coin": float(np.mean(coin[s], 0)[0])} for s in sets}
    w = world(g, 200000)
    out["world"] = {"course": float(w["course"].mean()), "in the club: with course": float(w["club"][w["course"] == 1].mean()), "in the club: without": float(w["club"][w["course"] == 0].mean()), "test": [float(w["test"].mean()), float(w["test"].std())],
                    "in the club, test with and without course": [float(w["test"][(w["club"] == 1) & (w["course"] == k)].mean()) for k in (1, 0)], "not in the club": [float(w["test"][(w["club"] == 0) & (w["course"] == k)].mean()) for k in (1, 0)]}
    M = []
    for _ in range(1000):                       # the exception: two hidden things, h1 -> course, h2 -> test, both -> z, and z came before
        n = 2000
        h1, h2 = g.normal(0, 1, n), g.normal(0, 1, n)
        z = h1 + h2 + g.normal(0, 0.5, n)
        course = (h1 + g.normal(0, 1, n) > 0).astype(float)
        m = dict(course=course, z=z, test=50 + 10 * course + 8 * h2 + g.normal(0, 6, n))
        M.append([fit(m, ())[0], fit(m, ("z",))[0]])
    out["exception"] = dict(zip(("nothing held", "the earlier column held"), np.mean(M, 0).tolist()))
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
    print(json.dumps({k: v for k, v in out.items() if k != "400 on screen"}, indent=1), out["400 on screen"]["r town"], out["400 on screen"]["r school"], out["400 on screen"]["n in"])
