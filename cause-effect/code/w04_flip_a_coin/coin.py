"""python coin.py: who gets the learning app? If people choose, the app looks great. If a coin chooses, we see the truth. Writes results.json.

A made-up school. Every pupil has a hidden drive (nobody measured it), which moves the test score, and the wish to use the app.
The app brings exactly TRUE = 3 points. All results are from 2,000 schools, except the one school in the video.
"""
import json
from pathlib import Path

import numpy as np

TRUE, SCHOOLS = 3.0, 2000
TRAITS = ("drive (hidden)", "sleep", "books at home", "age", "way to school", "shoe size")


def pupils(g, n):
    """drive and five more traits, each around 0 with spread 1. Drive, sleep and books belong together a little."""
    z = g.normal(size=(n, 6))
    z[:, 1] = 0.5 * z[:, 0] + np.sqrt(1 - 0.25) * z[:, 1]
    z[:, 2] = 0.4 * z[:, 0] + np.sqrt(1 - 0.16) * z[:, 2]
    return z


def score(g, z, app):
    return 60 + 7 * z[:, 0] + 2 * z[:, 1] + 2 * z[:, 2] + TRUE * app + g.normal(0, 5, len(z))


def choose(g, z):
    """Everybody decides alone: the more drive, the more likely."""
    return g.random(len(z)) < 1 / (1 + np.exp(-1.5 * z[:, 0]))


def coin(g, n):
    """Exactly half of the pupils, drawn at random."""
    a = np.zeros(n, bool)
    a[g.permutation(n)[: n // 2]] = True
    return a


gap = lambda y, a: float(y[a].mean() - y[~a].mean())


def equal(y, a, *cols):
    """The difference with some columns held equal (least squares, as in episode 2)."""
    return float(np.linalg.lstsq(np.column_stack([a * 1.0, np.ones(len(y)), *cols]), y, rcond=None)[0][0])


def spread(v):
    lo, mid, hi = np.percentile(v, [2.5, 50, 97.5])
    return {"middle": float(mid), "low": float(lo), "high": float(hi)}


if __name__ == "__main__":
    out, g = {"true": TRUE}, np.random.default_rng(4)
    # 1. choice against coin, 1,000 pupils in each school
    C, H, K, bc, bk = [], [], [], [], []
    for _ in range(SCHOOLS):
        z = pupils(g, 1000)
        a = choose(g, z)
        y = score(g, z, a)
        C.append(gap(y, a))
        H.append(equal(y, a, z[:, 1], z[:, 2], z[:, 3]))
        bc.append([gap(z[:, j], a) for j in range(6)])
        a = coin(g, 1000)
        y = score(g, z, a)
        K.append(gap(y, a))
        bk.append([gap(z[:, j], a) for j in range(6)])
    out["choice"], out["choice, sleep, books and age held equal"], out["coin"] = spread(C), spread(H), spread(K)
    out["difference of the groups"] = {t: {"choice, typical size": float(np.median(np.abs(bc), 0)[j]), "choice, average": float(np.mean(bc, 0)[j]), "coin, typical size": float(np.median(np.abs(bk), 0)[j]), "coin, average": float(np.mean(bk, 0)[j])} for j, t in enumerate(TRAITS)}
    # 2. the coin with few pupils
    out["size"] = {}
    for n in (10, 20, 50, 100, 400, 1000, 4000):
        r, d = [], []
        for _ in range(SCHOOLS):
            z = pupils(g, n)
            a = coin(g, n)
            r.append(gap(score(g, z, a), a))
            d.append(abs(gap(z[:, 0], a)))
        out["size"][n] = spread(r) | {"app looks harmful": float(np.mean(np.array(r) < 0)), "drive differs by": float(np.median(d))}
    # 3. the coin says "app", but not everybody opens it. Who opens it? Those with drive
    U, A, S, share = [], [], [], []
    for _ in range(SCHOOLS):
        z = pupils(g, 1000)
        told = coin(g, 1000)
        used = told & choose(g, z)
        y = score(g, z, used)
        U.append(gap(y, used))                                  # users against all others
        A.append(gap(y, told))                                  # as the coin said
        share.append(used[told].mean())
        S.append(A[-1] / share[-1])
    out["not everybody opens it"] = {"share": float(np.mean(share)), "users against the rest": spread(U), "as the coin said": spread(A), "as the coin said, divided by the share": spread(S)}
    # the one school in the video: the first of seed 41, 100 pupils, the same pupils twice
    g = np.random.default_rng(41)
    z = pupils(g, 100)
    a, b = choose(g, z), coin(g, 100)
    out["one"] = {"drive": z[:, 0].tolist(), "choice": a.tolist(), "coin": b.tolist(), "drive, choice": [float(z[a, 0].mean()), float(z[~a, 0].mean())], "drive, coin": [float(z[b, 0].mean()), float(z[~b, 0].mean())]}
    print(json.dumps({k: v for k, v in out.items() if k != "one"}, indent=1), out["one"]["drive, choice"], out["one"]["drive, coin"], a.sum())
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
