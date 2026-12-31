"""python importance.py: which column does the forest use? Writes results.json.

The forest of episode 9 (200 trees, 6 columns at each question) on the plain bike table, and the test weeks of the scoreboard.
  shuffle  mix one column of the test table, so that every hour gets the value of another hour, and look how much worse the same forest gets
  remove   take one column out of the table, and grow a new forest without it
Then the same with a second copy of a column in the table. Nothing is chosen here, so we may look at the test weeks.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1] / d) for d in ("", "b03_better_columns", "b08_twenty_questions")]
from columns import draws, past, test
from tree import NAMES, Tree, table

TREES, COLUMNS = 200, 6
ERR = lambda p, y: float(np.abs(p - y).mean())


def one(job):
    """One tree, and its guesses for every version of the new table."""
    A, a, tables, seed, columns = job
    rng = np.random.default_rng(seed)
    ix = rng.integers(0, len(a), len(a))
    t = Tree(A[ix], a[ix], 99, columns=columns, rng=rng)
    used = np.zeros(A.shape[1])
    np.add.at(used, [c for c in t.column if c >= 0], [g for c, g in zip(t.column, t.gain) if c >= 0])
    p = t.guess(np.concatenate(tables))          # all versions at once: much faster
    return np.split(p, np.cumsum([len(T) for T in tables])[:-1]), used


def forest(A, a, tables, pool, columns=COLUMNS):
    out = pool.map(one, [(A, a, tables, s, min(columns, A.shape[1])) for s in range(TREES)], chunksize=4)
    return [np.mean([o[0][i] for o in out], 0) for i in range(len(tables))], sum(o[1] for o in out)


def shuffled(B, js, seed):
    """The columns js of all rows, in another order (the same order for all of them)."""
    C, o = B.copy(), np.random.default_rng(seed).permutation(len(B))
    for j in js:
        C[:, j] = B[o, j]
    return C


def study(A, a, B, b, groups, pool, times=10):
    """The error of the forest, and how much worse it gets when each group of columns is shuffled (average of ten shuffles)."""
    names = list(groups)
    P, used = forest(A, a, [B] + [shuffled(B, groups[n], s) for n in names for s in range(times)], pool)
    base = np.abs(P[0] - b)
    out = {}
    for i, n in enumerate(names):
        e = np.array([np.abs(p - b) for p in P[1 + i * times:1 + (i + 1) * times]])
        d = e.mean(0) - base
        out[n] = {"worse by": float(d.mean()), "range": np.percentile([d[x].mean() for x in D], [2.5, 97.5]).tolist(), "lowest and highest shuffle": [float((e.mean(1) - base.mean()).min()), float((e.mean(1) - base.mean()).max())]}
    return float(base.mean()), out, (used / used.sum()).tolist(), P[0]


if __name__ == "__main__":
    pool = Pool(6)
    (A, a), (B, b) = table(past), table(test)
    D = draws(test)
    single = {n: [j] for j, n in enumerate(NAMES)}
    base, shuf, used, p0 = study(A, a, B, b, single, pool)
    out = {"error": base, "shuffle": shuf, "share of the work inside the trees": dict(zip(NAMES, used)), "remove": {}}
    print("forest", round(base, 1))
    e0 = np.abs(p0 - b)
    for j, n in enumerate(NAMES):
        keep = [i for i in range(8) if i != j]
        (p,), _ = forest(A[:, keep], a, [B[:, keep]], pool)
        d = np.abs(p - b) - e0
        out["remove"][n] = {"worse by": float(d.mean()), "range": np.percentile([d[x].mean() for x in D], [2.5, 97.5]).tolist()}
        print(f"{n:12} shuffle +{shuf[n]['worse by']:6.1f} {np.round(shuf[n]['range'], 1)}   remove +{d.mean():6.1f} {np.round(out['remove'][n]['range'], 1)}   inside the trees {100 * used[j]:.1f}%")
    out["copies"] = {}
    for n in ("hour", "temperature"):
        j = NAMES.index(n)
        A2, B2 = np.c_[A, A[:, j]], np.c_[B, B[:, j]]
        e, s, _, _ = study(A2, a, B2, b, {n: [j], "the copy": [8], "both": [j, 8]}, pool)
        out["copies"][n] = {"error": e, "shuffle": s}
        print("with a copy of", n, round(e, 1), {k: round(v["worse by"], 1) for k, v in s.items()})
    # the known hours: here the day number matters
    pick = np.random.default_rng(3).choice(len(a), 1308, replace=False)
    P, _ = forest(A, a, [A[pick]] + [shuffled(A[pick], [j], 0) for j in range(8)], pool)
    out["shuffle on known hours"] = {n: ERR(P[1 + j], a[pick]) - ERR(P[0], a[pick]) for j, n in enumerate(NAMES)}
    print("known hours", {k: round(v, 1) for k, v in out["shuffle on known hours"].items()})
    # an example of one shuffled column
    o = np.random.default_rng(0).permutation(len(B))
    first = [i for i, r in enumerate(test) if str(r["day"]) == "2012-09-19" and r["hour"] in (3, 8, 12, 17, 22)]
    out["example"] = [{"hour": int(B[i, 5]), "temperature": float(B[i, 0]), "bikes": float(b[i]), "shuffled hour": int(B[o[i], 5])} for i in first]
    print(out["example"])
    Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
