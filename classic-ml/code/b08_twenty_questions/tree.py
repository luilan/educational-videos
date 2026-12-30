"""python tree.py [--test]: a decision tree from scratch, on the bikes. Writes results.json with --test.

A tree asks one yes-or-no question after the other ("hour < 7?"), and answers with the average of the known hours that gave the same answers.
Each question is the one that makes the squared error smallest right now. The table is the plain one of episode 2: every column is a number.
The depth is chosen on the trial weeks (17 July to 10 September 2012), as in episode 3. Only --test opens the test weeks.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parents[1] / "b03_better_columns")]
from columns import TRIAL, draws, past, raw, simple, solve, guess, last, test
from data import TEST

NAMES = ["temperature", "humidity", "wind", "weather", "workday", "hour", "month", "day number"]


def table(rows):
    return np.array([raw(r)[1:] for r in rows], float), np.array([r["bikes"] for r in rows], float)


class Tree:
    """Nodes in lists: column (-1 for an answer), limit, the two next nodes, value, how many hours."""

    def __init__(self, X, y, depth, least=1, columns=None, rng=None):
        self.column, self.limit, self.low, self.high, self.value, self.n, self.gain = [], [], [], [], [], [], []
        self.values = [np.unique(X[:, j]) for j in range(X.shape[1])]
        self.codes = [np.searchsorted(v, X[:, j]) for j, v in enumerate(self.values)]
        self.y, self.least, self.columns, self.rng = y, least, columns, rng
        self.grow(np.arange(len(y)), depth)
        del self.codes, self.y

    def best(self, ix):
        """The question with the smallest squared error: try every column and every limit."""
        y, best = self.y[ix], (1e-9, None, None)
        total, n = y.sum(), len(ix)
        js = range(len(self.codes)) if self.columns is None else self.rng.choice(len(self.codes), self.columns, replace=False)
        for j in js:
            c, m = self.codes[j][ix], len(self.values[j])
            count, s = np.bincount(c, minlength=m).cumsum()[:-1], np.bincount(c, y, m).cumsum()[:-1]
            ok = (count >= self.least) & (n - count >= self.least)
            if ok.any():
                with np.errstate(divide="ignore", invalid="ignore"):
                    gain = np.where(ok, s ** 2 / count + (total - s) ** 2 / (n - count) - total ** 2 / n, -1)
                k = int(gain.argmax())
                if gain[k] > best[0]:
                    present = np.unique(c)
                    after = present[np.searchsorted(present, k, "right")]          # the limit is halfway to the next value that exists here
                    best = (float(gain[k]), j, float(self.values[j][present[np.searchsorted(present, k, "right") - 1]] + self.values[j][after]) / 2)
        return best

    def grow(self, ix, depth):
        i = len(self.value)
        for a, v in ((self.column, -1), (self.limit, 0.), (self.low, -1), (self.high, -1), (self.value, float(self.y[ix].mean())), (self.n, len(ix)), (self.gain, 0.)):
            a.append(v)
        if depth and len(ix) >= 2 * self.least:
            gain, j, limit = self.best(ix)
            if j is not None:
                yes = self.values[j][self.codes[j][ix]] < limit
                self.column[i], self.limit[i], self.gain[i] = int(j), limit, gain
                self.low[i] = self.grow(ix[yes], depth - 1)
                self.high[i] = self.grow(ix[~yes], depth - 1)
        return i

    def guess(self, X):
        column, limit, low, high = map(np.array, (self.column, self.limit, self.low, self.high))
        at = np.zeros(len(X), int)
        while (go := column[at] >= 0).any():
            i = at[go]
            at[go] = np.where(X[go, column[i]] < limit[i], low[i], high[i])
        return np.array(self.value)[at]

    def answers(self):
        return self.column.count(-1)


def show(t, names, i=0, depth=3, pad=""):
    if t.column[i] < 0 or not depth:
        print(f"{pad}{t.value[i]:.0f} bikes ({t.n[i]} hours)")
        return {"answer": t.value[i], "hours": t.n[i]}
    print(f"{pad}{names[t.column[i]]} < {t.limit[i]:g}?   ({t.n[i]} hours, average {t.value[i]:.0f})")
    return {"question": names[t.column[i]], "limit": t.limit[i], "average": t.value[i], "hours": t.n[i], "yes": show(t, names, t.low[i], depth - 1, pad + "    "), "no": show(t, names, t.high[i], depth - 1, pad + "    ")}


DEPTHS = list(range(1, 21)) + [30]
ERR = lambda p, y: float(np.abs(p - y).mean())


def by_depth(A, a, B, b, least=1):
    out = {}
    for d in DEPTHS:
        t = Tree(A, a, d, least)
        out[d] = {"known": ERR(t.guess(A), a), "new": ERR(t.guess(B), b), "answers": t.answers()}
    return out


if __name__ == "__main__":
    old, new = [r for r in past if r["day"] < TRIAL], [r for r in past if r["day"] >= TRIAL]
    (A, a), (B, b) = table(old), table(new)
    out = {"trial": by_depth(A, a, B, b), "trial, at least 20 hours in each answer": by_depth(A, a, B, b, 20)}
    for k in out:
        print(k, *[f"\n  {d:2}: known {v['known']:6.1f}  new {v['new']:6.1f}  answers {v['answers']}" for d, v in out[k].items()])
    if "--test" in sys.argv:
        depth = min(DEPTHS, key=lambda d: out["trial"][d]["new"])
        (A, a), (B, b) = table(past), table(test)
        out["depth"] = depth
        out["test by depth"] = by_depth(A, a, B, b)
        t = Tree(A, a, depth)
        out["tree"] = show(t, NAMES)
        g = {"tree": t.guess(B), "deepest tree": Tree(A, a, 99).guess(B), "raw line": guess(test, raw, solve(past, raw)), "simple guess": simple(last(past, TEST), test)}
        D = draws(test)
        out["test"] = {}
        for k, p in g.items():
            e, d = np.abs(p - b), np.abs(p - b) - np.abs(g["tree"] - b)
            out["test"][k] = {"error": e.mean(), "range": np.percentile([e[x].mean() for x in D], [2.5, 97.5]).tolist(), "tree is better by": [d.mean(), *np.percentile([d[x].mean() for x in D], [2.5, 97.5]).tolist()],
                              "too low by": float((b - p).mean())}
            print(k, out["test"][k])
        used = np.zeros(len(NAMES))
        for c, v in zip(t.column, t.gain):
            if c >= 0:
                used[c] += v
        out["share of the work"] = dict(zip(NAMES, (used / used.sum()).tolist()))
        # useless columns: does the tree ignore them?
        rng = np.random.default_rng(0)
        out["100 random columns"] = {}
        for m in (10, 100):
            N1, N2 = rng.normal(size=(len(A), m)), rng.normal(size=(len(B), m))
            u = Tree(np.c_[A, N1], a, depth)
            out["100 random columns" if m == 100 else "10 random columns"] = {"error": ERR(u.guess(np.c_[B, N2]), b), "questions": sum(c >= 0 for c in u.column), "about random columns": sum(c >= len(NAMES) for c in u.column),
                                              "error, depth 5": ERR(Tree(np.c_[A, N1], a, 5).guess(np.c_[B, N2]), b), "error, depth 5, without": ERR(Tree(A, a, 5).guess(B), b)}
        out["largest answer"], out["largest truth"] = max(t.value), b.max()
        print({k: v for k, v in out.items() if k not in ("trial", "trial, at least 20 hours in each answer", "test by depth", "tree", "test")})
        print(*[f"\n  {d:2}: known {v['known']:6.1f}  new {v['new']:6.1f}  answers {v['answers']}" for d, v in out["test by depth"].items()])
        Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
