"""python many.py: how many pupils does an experiment need? A real effect can hide in noise, and small studies that find it exaggerate it. Writes results.json.

The made-up school of episode 4 again. A coin chooses, and the app brings exactly 3 points (or 0, or 1.5).
A study "finds something" if the difference is so large that chance alone makes it in fewer than 5 of 100 studies (|t| above the limit of the t distribution, two sides).
Last year's score: a second test, taken before the coin. It contains the same drive, sleep and books, and its own luck of the day.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1] / "w04_flip_a_coin"))
from coin import coin, pupils

SIZES, STUDIES = (20, 40, 100, 200, 400, 800, 1600), 4000


def t_limit(df, _cache={}):
    """The limit that chance passes in 5 of 100 studies: from 400,000 drawn t values (NumPy only)."""
    if df not in _cache:
        g = np.random.default_rng(df)
        _cache[df] = 1.96 if df > 1000 else float(np.quantile(np.abs(g.normal(size=400000) / np.sqrt(g.chisquare(df, 400000) / df)), 0.95))
    return _cache[df]


def study(g, n, true, before=False):
    """One experiment with n pupils: the difference, and is it a find?"""
    z = pupils(g, n)
    a = coin(g, n)
    base = 60 + 7 * z[:, 0] + 2 * z[:, 1] + 2 * z[:, 2]
    y = base + true * a + g.normal(0, 5, n)
    X = np.column_stack([a * 1.0, np.ones(n)] + ([base + g.normal(0, 5, n)] if before else []))
    XX = np.linalg.inv(X.T @ X)
    w = XX @ X.T @ y
    e = y - X @ w
    df = n - X.shape[1]
    return w[0], abs(w[0]) / np.sqrt(e @ e / df * XX[0, 0]) > t_limit(df)


def studies(g, n, true, before=False, times=STUDIES):
    d, f = np.array([study(g, n, true, before) for _ in range(times)]).T
    f = f > 0
    return {"finds": float(f.mean()), "average of all": float(d.mean()), "average of the finds": float(d[f].mean()), "size of the finds": float(np.abs(d[f]).mean()), "finds with the wrong sign": float((d[f] < 0).mean()), "smallest find": float(np.abs(d[f]).min())}


if __name__ == "__main__":
    g = np.random.default_rng(5)
    z = pupils(g, 1000000)
    sd = float((7 * z[:, 0] + 2 * z[:, 1] + 2 * z[:, 2] + g.normal(0, 5, len(z))).std())
    out = {"spread of the scores": sd, "rule of thumb": {str(t): 2 * 16 * sd * sd / t / t for t in (6, 3, 1.5)}}
    print("spread", round(sd, 2), "pupils for 80% (rule: 32 x spread squared / effect squared)", {k: round(v) for k, v in out["rule of thumb"].items()})
    for name, true, before in (("app 3 points", 3.0, False), ("app 0 points", 0.0, False), ("app 1.5 points", 1.5, False), ("app 3 points, with last year's score", 3.0, True)):
        out[name] = {}
        for n in SIZES + ((3200,) if true == 1.5 else ()):
            out[name][n] = r = studies(g, n, true, before)
            print(f"{name:40} {n:5}", {k: round(v, 3) for k, v in r.items()})
    # the 20 studies that the video shows: the first ones of seed 55, not chosen
    g = np.random.default_rng(55)
    for n in (40, 400):
        d, f = np.array([study(g, n, 3.0) for _ in range(20)]).T
        out[f"twenty studies, {n}"] = {"difference": d.tolist(), "find": (f > 0).tolist()}
        print(n, np.round(d, 1), int(f.sum()))
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
