"""python groups.py: k-means from scratch, on 342 penguins. Writes results.json.

Put k centres somewhere. Each penguin goes to the nearest centre, each centre moves to the middle of its penguins, and again, until nothing changes.
The method sees four measurements (scaled, as in episode 7) and never the species. We only use the species afterwards, to look at the groups.
"""
import json
import sys
from collections import Counter
from itertools import permutations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import PENGUIN, penguins

P = penguins()
RAW = np.array([[r[c] for c in PENGUIN] for r in P])
X = (RAW - RAW.mean(0)) / RAW.std(0)
SPECIES = ("Adelie", "Chinstrap", "Gentoo")
TRUE = np.array([SPECIES.index(r["species"]) for r in P])


def far(X, C):
    return ((X[:, None] - C[None]) ** 2).sum(2)


def kmeans(X, start, steps=100):
    """Returns the groups, the centres, the error (sum of squared distances) and every step on the way."""
    C, way = start.copy(), []
    for _ in range(steps):
        g = far(X, C).argmin(1)
        way.append((C.copy(), g))
        new = np.array([X[g == j].mean(0) if (g == j).any() else C[j] for j in range(len(C))])
        if np.allclose(new, C):
            break
        C = new
    g = far(X, C).argmin(1)
    return g, C, float(far(X, C).min(1).sum()), way


def random_start(X, k, rng):
    return X[rng.choice(len(X), k, replace=False)]


def spread_start(X, k, rng):
    """k-means++: the next centre is a penguin far away from the centres that we have (the farther, the more likely)."""
    C = X[[rng.integers(len(X))]]
    while len(C) < k:
        d = far(X, C).min(1)
        C = np.vstack([C, X[rng.choice(len(X), p=d / d.sum())]])
    return C


def best(X, k, tries=50, seed=0):
    rng = np.random.default_rng(seed)
    return min((kmeans(X, spread_start(X, k, rng)) for _ in range(tries)), key=lambda r: r[2])


def match(g, k=3):
    """How many penguins are in the group of their species, with the best names for the groups?"""
    return max(sum(int((TRUE[g == j] == p[j]).sum()) for j in range(k)) for p in permutations(range(3), k))


def silhouette(X, g):
    """For each penguin: is it closer to its own group than to the next one? 1 is best, below 0 is wrong."""
    d = np.sqrt(np.maximum(far(X, X), 0))
    s = []
    for i in range(len(X)):
        own = g == g[i]
        a = d[i, own].sum() / max(own.sum() - 1, 1)
        b = min(d[i, g == j].mean() for j in set(g.tolist()) if j != g[i])
        s.append((b - a) / max(a, b))
    return float(np.mean(s))


if __name__ == "__main__":
    out = {"penguins": len(P), "species": Counter(r["species"] for r in P)}
    g, C, e, _ = best(X, 3)
    out["three groups"] = {"error": e, "right": match(g), "table": [[int(((g == j) & (TRUE == s)).sum()) for s in range(3)] for j in range(3)], "centres": (C * RAW.std(0) + RAW.mean(0)).tolist()}
    print(out)
    # the start: 1,000 random starts, and 1,000 spread ones
    for name, f in (("random start", random_start), ("spread start", spread_start)):
        rng = np.random.default_rng(1)
        runs = [kmeans(X, f(X, 3, rng)) for _ in range(1000)]
        errors = np.array([r[2] for r in runs])
        good = errors < e * 1.001
        out[name] = {"best": float(errors.min()), "worst": float(errors.max()), "share that finds the best": float(good.mean()), "right": Counter(match(r[0]) for r in runs).most_common(6), "steps": float(np.mean([len(r[3]) for r in runs])),
                     "different ends": Counter(np.round(errors, 0).tolist()).most_common(8)}
        print(name, out[name])
        if f is random_start:
            i = int(errors.argmax())
            bad = runs[i]
            out["a bad start"] = {"error": bad[2], "right": match(bad[0]), "table": [[int(((bad[0] == j) & (TRUE == s)).sum()) for s in range(3)] for j in range(3)]}
            print(out["a bad start"])
    # how many groups?
    out["k"] = {}
    for k in range(1, 9):
        gk, Ck, ek, _ = best(X, k)
        out["k"][k] = {"error": ek, "silhouette": silhouette(X, gk) if k > 1 else None, "groups": [dict(Counter(P[i]["species"] + " " + P[i]["sex"] for i in np.where(gk == j)[0])) for j in range(k)]}
        print(k, round(ek, 1), out["k"][k]["silhouette"], out["k"][k]["groups"] if k < 7 else "")
    # without scaling: the body mass (in grams) decides
    gr, _, _, _ = best(RAW, 3)
    out["not scaled"] = {"right": match(gr), "table": [[int(((gr == j) & (TRUE == s)).sum()) for s in range(3)] for j in range(3)]}
    print("not scaled", out["not scaled"])
    # data without any groups: k-means finds three all the same
    N = np.random.default_rng(5).normal(size=X.shape)
    gn, _, en, _ = best(N, 3)
    out["pure noise"] = {"sizes": sorted(np.bincount(gn).tolist()), "error, share of k = 1": en / float(((N - N.mean(0)) ** 2).sum()), "silhouette": silhouette(N, gn), "penguins, share of k = 1": e / out["k"][1]["error"]}
    print(out["pure noise"])
    out["noise map"] = {"points": N[:, :2].tolist(), "groups": gn.tolist(), "sizes": np.bincount(gn).tolist()}
    # two measurements for the picture: every step of one good and one bad start
    two = X[:, [0, 2]]
    out["map"] = {"points": two.tolist(), "species": TRUE.tolist(), "groups": g.tolist(), "bad groups": bad[0].tolist()}
    for name, seed_error in (("good way", e), ("bad way", bad[2])):
        rng = np.random.default_rng(1)
        r = next(r for r in (kmeans(X, random_start(X, 3, rng)) for _ in range(1000)) if abs(r[2] - seed_error) < 1e-6 and len(r[3]) >= 4)
        out[name] = [{"centres": c[:, [0, 2]].tolist(), "groups": q.tolist()} for c, q in r[3]]
        print(name, len(r[3]), "steps")
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=None))
