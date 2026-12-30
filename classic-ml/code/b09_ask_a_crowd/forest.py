"""python forest.py [--test]: a random forest from scratch, on the bikes. Writes results.json with --test.

Many deep trees (episode 8), and the average of their answers. Two tricks make the trees different:
  rows     each tree learns from its own draw of the hours: as many as there are, but some twice and some not at all
  columns  at each question, a tree may choose only between a few columns, picked at random
The number of columns is chosen on the trial weeks (17 July to 10 September 2012). Only --test opens the test weeks.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1] / d) for d in ("", "b03_better_columns", "b08_twenty_questions")]
from columns import TRIAL, draws, guess, last, past, simple, solve, test, weather_by_time
from data import TEST
from tree import Tree, table

DEEP = 99
STEPS = (1, 2, 3, 5, 10, 20, 50, 100, 200)
ERR = lambda p, y: float(np.abs(p - y).mean())


def one(job):
    """One tree of the forest: its guesses for the new hours, and which known hours it has never seen."""
    A, a, B, seed, columns, rows, depth = job
    rng = np.random.default_rng(seed)
    ix = rng.integers(0, len(a), len(a)) if rows else np.arange(len(a))
    t = Tree(A[ix], a[ix], depth, columns=columns, rng=rng)
    unseen = np.setdiff1d(np.arange(len(a)), ix)
    own = np.full(len(a), np.nan)
    if len(unseen):
        own[unseen] = t.guess(A[unseen])
    return t.guess(B), own


def forest(A, a, B, trees, columns, rows=True, depth=DEEP, pool=None):
    """The guesses of all trees, one row for each."""
    out = pool.map(one, [(A, a, B, s, columns, rows, depth) for s in range(trees)], chunksize=2)
    return np.array([o[0] for o in out]), np.array([o[1] for o in out])


if __name__ == "__main__":
    pool = Pool(6)
    old, new = [r for r in past if r["day"] < TRIAL], [r for r in past if r["day"] >= TRIAL]
    (A, a), (B, b) = table(old), table(new)
    out = {"trial": {}}
    for name, m, rows in [("rows only", None, True)] + [(f"rows, {m} columns", m, True) for m in (1, 2, 3, 4, 5, 6)] + [("4 columns, all rows", 4, False)]:
        P, _ = forest(A, a, B, 60, m, rows, pool=pool)
        out["trial"][name] = {"one tree": float(np.mean([ERR(p, b) for p in P])), "60 trees": ERR(P.mean(0), b)}
        print(f"trial  {name:20}", {k: round(v, 1) for k, v in out["trial"][name].items()})
    if "--test" in sys.argv:
        best = min((k for k in out["trial"] if k.startswith("rows")), key=lambda k: out["trial"][k]["60 trees"])
        m = None if best == "rows only" else int(best.split()[1])
        out["columns at each question"] = m
        (A, a), (B, b) = table(past), table(test)
        P, own = forest(A, a, B, 200, m, pool=pool)
        same, _ = forest(A, a, B, 5, None, False, pool=pool)
        out["identical trees"] = {"one": ERR(same[0], b), "five": ERR(same.mean(0), b), "largest difference between two trees": float(np.abs(same - same[0]).max())}
        alone = [ERR(p, b) for p in P]
        out["single trees"] = {"average": float(np.mean(alone)), "best": min(alone), "worst": max(alone)}
        rng = np.random.default_rng(0)
        out["by number of trees"] = {n: float(np.mean([ERR(P[rng.choice(200, n, replace=False)].mean(0), b) for _ in range(20 if n < 200 else 1)])) for n in STEPS}
        out["in order"] = [ERR(P[:n].mean(0), b) for n in range(1, 201)]
        E = P - b
        c = np.corrcoef(E[:60])
        out["two trees make similar mistakes"] = float(c[np.triu_indices(60, 1)].mean())
        out["hours a tree never sees"] = float(np.isnan(own).mean() * -1 + 1)
        out["error on the hours that a tree never saw"] = ERR(np.nanmean(own, 0), a)
        g = {"forest": P.mean(0), "one tree": P[0], "tree, 10 questions": Tree(A, a, 10).guess(B), "line, better columns": guess(test, weather_by_time, solve(past, weather_by_time)), "simple guess": simple(last(past, TEST), test)}
        g["forest and line, half each"] = (g["forest"] + g["line, better columns"]) / 2
        D = draws(test)
        out["test"] = {}
        for k, p in g.items():
            e, d = np.abs(p - b), np.abs(p - b) - np.abs(g["forest"] - b)
            out["test"][k] = {"error": float(e.mean()), "range": np.percentile([e[x].mean() for x in D], [2.5, 97.5]).tolist(), "forest is better by": [float(d.mean()), *np.percentile([d[x].mean() for x in D], [2.5, 97.5]).tolist()],
                              "too low by": float((b - p).mean())}
            print(k, out["test"][k])
        i = next(i for i, r in enumerate(test) if str(r["day"]) == "2012-09-19" and r["hour"] == 17)
        out["example"] = {"day": "2012-09-19", "hour": 17, "trees": P[:12, i].tolist(), "forest": float(P[:, i].mean()), "truth": float(b[i]), "error of the 12 alone": float(np.abs(P[:12, i] - b[i]).mean())}
        out["largest answer"], out["largest truth"] = float(P.mean(0).max()), float(b.max())
        print({k: v for k, v in out.items() if k not in ("trial", "test", "in order")})
        Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
