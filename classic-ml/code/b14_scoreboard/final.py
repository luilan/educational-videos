"""python final.py rehearsal | sealed: every method of the series on one scoreboard. Writes rehearsal.json or results.json.

rehearsal   learn from everything before 11 Sept 2012, test on the known test weeks. It has to give the numbers of episodes 1 to 13. No language model.
sealed      learn from everything before 6 Nov 2012, test on the last eight weeks. Runs only once: it stops if results.json exists.

Written down before the closed weeks were opened (31 Dec 2026), and not changed afterwards:
  - All settings come from the trial weeks (17 July to 10 Sept 2012) in the earlier episodes. Nothing is chosen again.
  - "forest and network" is the plain average of the two. It looked good on the test weeks in episode 13, so here it gets its fair test.
  - The language models get the last 336 known hours as text and one day at a time, one answer for each day, for all days.
  - What we expect: "forest and network" first, the simple guess far behind.
  - The score is the mean absolute error in bikes per hour. Ranges: 95%, whole days drawn again and again.
"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE.parent / d) for d in ("", "b03_better_columns", "b05_yes_or_no", "b08_twenty_questions", "b09_ask_a_crowd", "b10_boosting", "b13_neural")]
import boost as boosting
import reader
from columns import draws, guess, last, raw, simple, solve, weather_by_time
from data import SEALED, TEST, bikes
from network import train, wide
from tree import Tree, table


def one_tree(job):
    A, a, B, seed = job
    t, rng = time.process_time(), np.random.default_rng(seed)
    ix = rng.integers(0, len(a), len(a))
    tree = Tree(A[ix], a[ix], 99, columns=6, rng=rng)
    return tree.guess(B), len(tree.value), time.process_time() - t


def one_net(job):
    t = time.process_time()
    return train(job)[30], time.process_time() - t


def run(known, new, end, pool):
    """For each method: the guesses, the seconds on one core, and how many numbers it has to remember."""
    (A, a), (B, _) = table(known), table(new)
    out = {}
    def add(name, f, size):
        t = time.process_time()
        g = f()
        out[name] = (np.asarray(g, float), time.process_time() - t, size)
    add("average of the past", lambda: np.full(len(new), a.mean()), 1)
    add("simple guess", lambda: simple(last(known, end), new), 48)
    add("line, plain table", lambda: guess(new, raw, solve(known, raw)), 9)
    add("line, better columns", lambda: guess(new, weather_by_time, solve(known, weather_by_time)), len(weather_by_time(new[0])))
    kept = []
    add("one tree", lambda: (kept.append(Tree(A, a, 10)), kept[0].guess(B))[1], 0)
    out["one tree"] = (*out["one tree"][:2], len(kept[0].value))
    R = pool.map(one_tree, [(A, a, B, s) for s in range(200)], chunksize=2)
    out["forest"] = (np.mean([r[0] for r in R], 0), sum(r[2] for r in R), sum(r[1] for r in R))
    nodes = []
    class Counted(Tree):
        def __init__(self, *k, **w):
            super().__init__(*k, **w)
            nodes.append(len(self.value))
    boosting.Tree = Counted
    add("boosting", lambda: boosting.boost(A, a, B, 8, .03, 332)[1][-1], 0)
    out["boosting"] = (*out["boosting"][:2], sum(nodes))
    (V, v), (W, _) = wide(known), wide(new)
    R = pool.map(one_net, [(V, v, W, 32, s, "number", 30) for s in range(5)])
    out["network"] = (np.mean([r[0] for r in R], 0), sum(r[1] for r in R), 5 * ((V.shape[1] + 1) * 32 + 33 * 32 + 33))
    f, n = out["forest"], out["network"]
    out["forest and network"] = ((f[0] + n[0]) / 2, f[1] + n[1], f[2] + n[2])
    return out


def read(known, new, model):
    """One answer of the language model for each day."""
    by = {}
    for i, r in enumerate(new):
        by.setdefault(r["day"], []).append(i)
    days = list(by.values())
    with ThreadPoolExecutor(4) as ex:
        got = list(ex.map(lambda ix: reader.ask(reader.bikes(known, [new[i] for i in ix], "last two weeks"), model, len(ix)), days))
    g = np.full(len(new), np.nan)
    for ix, o in zip(days, got):
        if o:
            g[ix] = o["guesses"]
    ok = [o for o in got if o]
    return g, float(np.mean([o["seconds"] for o in ok])), sum(o["cost"] or 0 for o in ok), len(days) - len(ok)


if __name__ == "__main__":
    part = sys.argv[1]
    file = HERE / {"rehearsal": "rehearsal.json", "sealed": "results.json"}[part]
    if part == "sealed" and file.exists():
        sys.exit("The closed weeks were opened already.")
    rows = bikes(sealed=part == "sealed")
    start, end = (SEALED, None) if part == "sealed" else (TEST, SEALED)
    known, new = [r for r in rows if r["day"] < start], [r for r in rows if r["day"] >= start and (end is None or r["day"] < end)]
    y, D = np.array([r["bikes"] for r in new], float), draws(new)
    with Pool(6) as pool:
        got = run(known, new, start, pool)
    out = {"known hours": len(known), "new hours": len(new), "days": len({r["day"] for r in new}), "methods": {}, "language models": {}}
    G = {k: v[0] for k, v in got.items()}
    for k, v in got.items():
        out["methods"][k] = {"seconds": v[1], "numbers": v[2]}
    if part == "sealed":
        for m, name in (("haiku", "small language model"), ("sonnet", "bigger language model")):
            g, sec, cost, missing = read(known, new, m)
            G[name] = g
            out["methods"][name] = {}
            out["language models"][name] = {"seconds for a day": sec, "cost": cost, "days without an answer": missing}
    E = {k: np.abs(g - y) for k, g in G.items()}
    best = min(E, key=lambda k: np.nanmean(E[k]))
    first = np.array([[np.nanmean(e[d]) for e in E.values()] for d in D]).argmin(1)
    for i, (k, e) in enumerate(E.items()):
        d = e - E[best]
        out["methods"][k] |= {"error": float(np.nanmean(e)), "range": np.nanpercentile([np.nanmean(e[x]) for x in D], [2.5, 97.5]).tolist(), "too low by": float(np.nanmean(y - G[k])), "first in": float((first == i).mean()),
                              "worse than the best by": [float(np.nanmean(d)), *np.nanpercentile([np.nanmean(d[x]) for x in D], [2.5, 97.5]).tolist()], "guesses": np.round(G[k], 1).tolist()}
    out |= {"truth": y.tolist(), "hours": [[str(r["day"]), r["hour"], r["workday"]] for r in new]}
    file.write_text(json.dumps(out))
    for k, m in sorted(out["methods"].items(), key=lambda t: t[1]["error"]):
        print(f"{k:24} {m['error']:6.1f} {np.round(m['range'], 1)}  worse than the best by {np.round(m['worse than the best by'], 1)}  too low by {m['too low by']:6.1f}  first in {m['first in']:.0%}", m.get("seconds"), m.get("numbers"))
    print(out["language models"], len(new))
