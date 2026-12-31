"""python boost.py [--test]: gradient boosting from scratch, on the bikes. Writes results.json with --test.

Start with the average. Then again and again: look at the mistakes that are left, grow a small tree that guesses these mistakes, and add a part of its answer.
The part is called the step. Depth, step and the number of trees are chosen on the trial weeks (17 July to 10 September 2012). Only --test opens the test weeks.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1] / d) for d in ("", "b03_better_columns", "b08_twenty_questions", "b09_ask_a_crowd")]
from columns import TRIAL, draws, guess, last, past, simple, solve, test, weather_by_time
from data import TEST
from forest import forest
from tree import Tree, table

MOST = 1500
TRY = [(d, s) for d in (2, 4, 6, 8, 10) for s in (.03, .1, .3, 1.)]
ERR = lambda p, y: float(np.abs(p - y).mean())
MARKS = (1, 2, 3, 5, 10, 20, 50, 100, 200, 300, 500, 700, 1000, 1500)


def boost(A, a, B, depth, step, trees=MOST):
    """All guesses after each tree: for the known hours the error, for the new hours the guesses themselves."""
    known, new = np.full(len(a), a.mean()), np.full(len(B), a.mean())
    errors, out = [], []
    for _ in range(trees):
        t = Tree(A, a - known, depth, least=5)
        known += step * t.guess(A)
        new += step * t.guess(B)
        errors.append(ERR(known, a))
        out.append(new.copy())
    return np.array(errors), np.maximum(np.array(out), 0)


def trial(job):
    old, new = [r for r in past if r["day"] < TRIAL], [r for r in past if r["day"] >= TRIAL]
    (A, a), (B, b) = table(old), table(new)
    k, p = boost(A, a, B, *job)
    return k.tolist(), np.abs(p - b).mean(1).tolist()


if __name__ == "__main__":
    pool = Pool(6)
    runs = dict(zip(TRY, pool.map(trial, TRY, chunksize=1)))
    out = {"trial": {}}
    for (d, s), (k, e) in runs.items():
        n = int(np.argmin(e)) + 1
        out["trial"][f"depth {d}, step {s}"] = {"best number of trees": n, "best": e[n - 1], "after 1500": e[-1], "known, after 1500": k[-1], "by trees": {m: e[m - 1] for m in MARKS}, "known by trees": {m: k[m - 1] for m in MARKS}}
        print(f"trial  depth {d} step {s:4}: best {e[n - 1]:5.1f} with {n:4} trees; 100 trees {e[99]:5.1f}, 1500 trees {e[-1]:5.1f} (known hours {k[-1]:.1f})")
    if "--test" in sys.argv:
        (depth, step) = min(TRY, key=lambda j: min(runs[j][1]))
        trees = int(np.argmin(runs[depth, step][1])) + 1
        out["chosen"] = {"depth": depth, "step": step, "trees": trees}
        (A, a), (B, b) = table(past), table(test)
        jobs = [(A, a, B, depth, step), (A, a, B, depth, 1.)]
        (k, p), (k1, p1) = pool.starmap(boost, jobs)
        e = np.abs(p - b).mean(1)
        out["test by trees"] = {m: float(e[m - 1]) for m in MARKS}
        out["known by trees"] = {m: float(k[m - 1]) for m in MARKS}
        out["test by trees, step 1"] = {m: float(np.abs(p1[m - 1] - b).mean()) for m in MARKS}
        out["known by trees, step 1"] = {m: float(k1[m - 1]) for m in MARKS}
        F, _ = forest(A, a, B, 200, 6, pool=pool)
        g = {"boosting": p[trees - 1], "forest": F.mean(0), "line, better columns": guess(test, weather_by_time, solve(past, weather_by_time)), "tree, 10 questions": Tree(A, a, 10).guess(B), "simple guess": simple(last(past, TEST), test)}
        g["boosting and forest, half each"] = (g["boosting"] + g["forest"]) / 2
        g["boosting and line, half each"] = (g["boosting"] + g["line, better columns"]) / 2
        D = draws(test)
        out["test"] = {}
        for name, q in g.items():
            x, d = np.abs(q - b), np.abs(q - b) - np.abs(g["boosting"] - b)
            out["test"][name] = {"error": float(x.mean()), "range": np.percentile([x[i].mean() for i in D], [2.5, 97.5]).tolist(), "boosting is better by": [float(d.mean()), *np.percentile([d[i].mean() for i in D], [2.5, 97.5]).tolist()],
                                 "too low by": float((b - q).mean())}
            print(name, out["test"][name])
        # one hour, tree by tree
        i = next(i for i, r in enumerate(test) if str(r["day"]) == "2012-09-19" and r["hour"] == 17)
        out["example"] = {"day": "2012-09-19", "hour": 17, "truth": float(b[i]), "start": float(a.mean()), "by trees": {m: float(p[m - 1, i]) for m in MARKS}, "chosen": float(p[trees - 1, i])}
        out["largest answer"], out["largest truth"] = float(p[trees - 1].max()), float(b.max())
        print({v: w for v, w in out.items() if v not in ("trial", "test")})
        Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
