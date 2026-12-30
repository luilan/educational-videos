"""python line.py: linear regression from scratch on the bike table. Writes results.json.

A line gives every column one weight, adds everything up, and adds a constant. "Best" = the smallest sum of squared errors on the past.
We find the weights in two ways: in one step (the normal equations), and with gradient descent. Both must give the same weights.
Test weeks and error as in episode 1 (mean absolute error, 56 test days drawn again 2,000 times).
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import TEST, bikes, split

past, test = split(bikes())
recent = [r for r in past if r["day"] >= TEST - timedelta(days=56)]
COLUMNS = {"temperature": lambda r: r["temp"] * 47 - 8,      # the table stores (t + 8) / 47; this gives degrees Celsius
           "humidity": lambda r: r["humidity"] * 100,        # percent
           "wind": lambda r: r["wind"] * 67,                 # km/h
           "bad weather": lambda r: r["weather"],            # 1 clear ... 4 storm, as in the table
           "workday": lambda r: r["workday"], "hour": lambda r: r["hour"],
           "month": lambda r: r["month"],
           "days since the start": lambda r: (r["day"] - date(2011, 1, 1)).days}


def table(rows, names):
    return np.array([[1.0] + [COLUMNS[n](r) for n in names] for r in rows]), np.array([r["bikes"] for r in rows], float)


def one_step(X, y):
    """Where the squared error is smallest, its slope is zero: X'X w = X'y."""
    return np.linalg.solve(X.T @ X, X.T @ y)


def descent(X, y, steps=3000, rate=0.1):
    """Start with weights 0 and walk downhill. The columns are scaled first, otherwise the steps are far too big for some of them."""
    m, s = X[:, 1:].mean(0), X[:, 1:].std(0)
    Z = np.c_[np.ones(len(X)), (X[:, 1:] - m) / s]
    w, path = np.zeros(Z.shape[1]), []
    for i in range(steps):
        e = Z @ w - y
        path.append(float(np.mean(e ** 2)))
        w -= rate * 2 * Z.T @ e / len(y)
    back = w[1:] / s
    return np.r_[w[0] - back @ m, back], path


days = sorted({r["day"] for r in test})
of_day = [np.array([i for i, r in enumerate(test) if r["day"] == d]) for d in days]
rng = np.random.default_rng(0)
draws = [np.concatenate([of_day[i] for i in rng.integers(0, len(days), len(days))]) for _ in range(2000)]
ALL = list(COLUMNS)
RUNS = {"temperature": (["temperature"], past), "all columns but the date": ([c for c in ALL if c != "days since the start"], past), "all columns": (ALL, past),
        "all columns, last 8 weeks": (ALL, recent)}
if __name__ == "__main__":
    out = {"runs": {}}
    for name, (cols, rows) in RUNS.items():
        X, y = table(rows, cols)
        T, t = table(test, cols)
        w = one_step(X, y)
        g, path = descent(X, y)
        p = T @ w
        e = np.abs(p - t)
        lo, hi = np.percentile([e[d].mean() for d in draws], [2.5, 97.5])
        out["runs"][name] = {"weights": dict(zip(["constant"] + cols, w)), "descent": dict(zip(["constant"] + cols, g)), "largest difference in a guess": float(np.abs(T @ g - p).max()),
                             "error": e.mean(), "low": lo, "high": hi, "too low by": (t - p).mean(), "error on the past": np.abs(X @ w - y).mean(), "below zero": int((p < 0).sum()),
                             "path": path[:200], "by hour": [float(np.mean([v for v, r in zip(p, test) if r["hour"] == h and r["workday"] == 1])) for h in range(24)]}
        print(f"{name:28} error {e.mean():6.1f} [{lo:.1f}, {hi:.1f}]  past {np.abs(X @ w - y).mean():6.1f}  too low by {(t - p).mean():6.1f}  below zero {(p < 0).sum():4}  "
              f"descent differs by at most {np.abs(T @ g - p).max():.4f}\n    ", {k: round(float(v), 2) for k, v in out["runs"][name]["weights"].items()})
    # for the picture: temperature against bikes, and the average for each degree
    X, y = table(past, ["temperature"])
    r = np.random.default_rng(1).choice(len(y), 500, replace=False)
    out["dots"] = [[float(X[i, 1]), float(y[i])] for i in r]
    out["by 5 degrees"] = {int(k): [float(y[(X[:, 1] // 5) == k // 5].mean()), int(((X[:, 1] // 5) == k // 5).sum())] for k in range(-10, 40, 5) if ((X[:, 1] // 5) == k // 5).sum() > 30}
    out["descent, first steps"] = {n: descent(X, y, steps=n)[0].tolist() for n in (0, 1, 2, 3, 5, 8, 12, 20)}
    out["weather alone, last 8 weeks"] = {k: float(np.mean([r["bikes"] for r in recent if r["weather"] == k])) for k in (1, 2, 3)}
    truth = np.array([r["bikes"] for r in test])
    out["truth by hour"] = [float(np.mean([v for v, r in zip(truth, test) if r["hour"] == h and r["workday"] == 1])) for h in range(24)]
    print(out["by 5 degrees"], out["descent, first steps"], out["weather alone, last 8 weeks"])
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
