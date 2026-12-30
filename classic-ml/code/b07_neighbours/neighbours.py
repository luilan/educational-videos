"""python neighbours.py: k nearest neighbours from scratch on 5,320 wines. Writes results.json.

Guess the grade of a wine: find the k most similar wines and take the average of their grades. Error = how far the guess is from the real grade, on average.
Three parts at random: 60% known wines, 20% to choose k, 20% for the test. Copies of the same wine are removed first (one test shows why).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import WINE, wine

KS = (1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 75, 100, 200, 500, 1000)


def table(rows):
    return np.array([[r[c] for c in WINE] for r in rows]), np.array([r["grade"] for r in rows], float)


def parts(n, seed):
    o = np.random.default_rng(seed).permutation(n)
    return o[:int(.6 * n)], o[int(.6 * n):int(.8 * n)], o[int(.8 * n):]


def scale(X, known):
    """Every column gets the average 0 and the usual distance from it 1. The numbers come from the known wines only."""
    return (X - X[known].mean(0)) / X[known].std(0)


def distances(A, B):
    return np.sqrt(np.maximum((A ** 2).sum(1)[:, None] + (B ** 2).sum(1) - 2 * A @ B.T, 0))


def errors(X, y, known, new, ks=KS):
    """Absolute error of each new wine, for every k."""
    near = np.argsort(distances(X[new], X[known]), axis=1, kind="stable")[:, :max(ks)]
    total = y[known][near].cumsum(1)
    return {k: np.abs(total[:, k - 1] / k - y[new]) for k in ks}


def best_k(X, y, known, trial, ks=KS):
    e = errors(X, y, known, trial, ks)
    return min(ks, key=lambda k: e[k].mean())


def line(X, y, known, new):
    F = np.c_[np.ones(len(X)), X]
    return np.abs(F[new] @ np.linalg.lstsq(F[known], y[known], rcond=None)[0] - y[new])


def far(X, known, new):
    """How much closer is the nearest wine than a typical wine? 1 would mean: everybody is equally far away."""
    d = distances(X[new], X[known])
    return float(np.median(d.min(1) / np.median(d, 1)))


if __name__ == "__main__":
    rows = wine()
    X, y = table(rows)
    n = len(y)
    out = {"wines": n, "with copies": len(wine(True)), "red": sum(r["red"] for r in rows), "grades": {int(g): int((y == g).sum()) for g in np.unique(y)},
           "spread": dict(zip(WINE, X.std(0).tolist()))}
    known, trial, test = parts(n, 0)
    S = scale(X, known)
    out["parts"] = [len(known), len(trial), len(test)]
    share = X[known].var(0)
    out["share of the squared distance"] = dict(zip(WINE, (share / share.sum()).tolist()))
    print(out)
    out["trial curve"] = {name: {k: float(v.mean()) for k, v in errors(T, y, known, trial).items()} for name, T in (("raw", X), ("scaled", S))}
    for name, c in out["trial curve"].items():
        print(name, {k: round(v, 3) for k, v in c.items()})
    kr, ks = best_k(X, y, known, trial), best_k(S, y, known, trial)
    E = {"average": np.abs(y[known].mean() - y[test]), "raw, 1": errors(X, y, known, test, (1,))[1], "scaled, 1": errors(S, y, known, test, (1,))[1], "raw": errors(X, y, known, test, (kr,))[kr],
         "scaled": errors(S, y, known, test, (ks,))[ks], "line": line(S, y, known, test)}
    out["k"] = {"raw": kr, "scaled": ks}
    out["test"] = {k: float(v.mean()) for k, v in E.items()}
    print(out["k"], out["test"])
    pick = np.random.default_rng(1).integers(0, len(test), (4000, len(test)))
    out["scaled is better by"] = {k: [float((E[k] - E["scaled"]).mean()), *np.percentile((E[k] - E["scaled"])[pick].mean(1), [2.5, 97.5]).tolist()] for k in ("average", "raw", "line")}
    print(out["scaled is better by"])
    # useless columns: random numbers with the same spread as a scaled column
    out["useless columns"] = {}
    for m in (0, 5, 11, 25, 50, 100, 200, 500):
        T = np.c_[S, np.random.default_rng(2).normal(size=(n, m))]
        k = best_k(T, y, known, trial)
        out["useless columns"][m] = {"k": k, "error": float(errors(T, y, known, test, (k,))[k].mean()), "same k": float(errors(T, y, known, test, (ks,))[ks].mean()), "line": float(line(T, y, known, test).mean()),
                                     "nearest / typical distance": far(T, known, test)}
        print(m, out["useless columns"][m])
    # one example: a test wine and its nearest neighbours, raw and scaled
    d = distances(S[test], S[known])
    i = 0
    out["example"] = {"wine": rows[test[i]], "neighbours": [{**rows[known[j]], "distance": float(d[i, j])} for j in np.argsort(d[i])[:5]]}
    # a map with two of the 11 columns, for the picture: 200 known wines [alcohol, volatile acidity], scaled
    two = [WINE.index("alcohol"), WINE.index("volatile acidity")]
    out["map"] = {"known": S[known[:200]][:, two].tolist(), "wine": S[test[i], two].tolist(), "neighbours": S[known[np.argsort(d[i])[:5]]][:, two].tolist()}
    # the copies: the same split idea, but with all rows
    R = wine(True)
    A, b = table(R)
    kn, _, te = parts(len(b), 0)
    T = scale(A, kn)
    twin = distances(T[te], T[kn]).min(1) < 1e-6
    e = errors(T, b, kn, te, (1, ks))
    out["with copies in the table"] = {"k = 1": float(e[1].mean()), "k as above": float(e[ks].mean()), "test wines with a copy among the known": float(twin.mean()), "k = 1, only wines without a copy": float(e[1][~twin].mean())}
    print(out["with copies in the table"])
    # is it luck of the split? Ten other splits
    many = []
    for s in range(1, 11):
        a, t, c = parts(n, s)
        Z = scale(X, a)
        k1, k2 = best_k(X, y, a, t), best_k(Z, y, a, t)
        many.append([float(np.abs(y[a].mean() - y[c]).mean()), float(errors(X, y, a, c, (k1,))[k1].mean()), float(errors(Z, y, a, c, (k2,))[k2].mean()), float(line(Z, y, a, c).mean()), k1, k2])
    out["ten other splits: average, raw, scaled, line, k raw, k scaled"] = many
    for m in many:
        print([round(v, 3) for v in m])
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
