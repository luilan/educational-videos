"""python length.py: long texts collect more points. Three ways to handle the length, on the 113 open questions. Writes results.json.

  no        points as in episode 2: (1 + log times) x weight
  divide    the same points, divided by the number of words in the text
  bm25      weight x times (k + 1) / (times + k (1 - b + b length / average length)): b = 0 ignores the length, b = 1 counts it fully
k and b are chosen on four fifths of the questions and tested on the other fifth, five times.
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from cranfield import questions, texts, words

T = {n: words(w) for n, (_, w) in texts().items()}
Q = [(i, sorted(set(words(q))), g, q) for i, q, g in questions()]
KS, BS = (0.5, 1, 1.5, 2, 3, 5), (0, .1, .2, .3, .4, .5, .6, .7, .75, .8, .9, 1)


class Library:
    def __init__(self, T):
        self.tf = {n: Counter(w) for n, w in T.items()}
        self.len = {n: max(len(w), 1) for n, w in T.items()}
        self.mean = sum(self.len.values()) / len(T)
        self.at = {}
        for n, c in self.tf.items():
            for x, k in c.items():
                self.at.setdefault(x, []).append((n, k))
        self.idf = {x: math.log(len(T) / len(l)) for x, l in self.at.items()}

    def rank(self, q, way, k=1.5, b=.75, top=10):
        s = Counter()
        for x in q:
            w = self.idf.get(x, 0)
            if w:
                for n, t in self.at[x]:
                    s[n] += w * (t * (k + 1) / (t + k * (1 - b + b * self.len[n] / self.mean)) if way == "bm25" else 1 + math.log(t))
        if way == "divide":
            for n in s:
                s[n] /= self.len[n]
        return sorted(s, key=lambda n: (-s[n], n))[:top]


def ranges(d, n=10000, seed=2):
    rng = random.Random(seed)
    m = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n)]


def good(L, way, **a):
    """good texts in the first ten, for each question"""
    return [len(set(L.rank(q, way, **a)) & g) for _, q, g, _ in Q]


if __name__ == "__main__":
    L = Library(T)
    mean = lambda v: sum(v) / len(v)
    G = {(k, b): good(L, "bm25", k=k, b=b) for k in KS for b in BS}
    fold = [i % 5 for i in range(len(Q))]
    random.Random(3).shuffle(fold)
    cv, chosen = [0] * len(Q), []
    for f in range(5):
        best = max(G, key=lambda s: sum(v for v, h in zip(G[s], fold) if h != f))
        chosen.append(best)
        for i, h in enumerate(fold):
            if h == f:
                cv[i] = G[best][i]
    R = {"no": good(L, "no"), "divide": good(L, "divide"), "bm25, b = 0": G[1.5, 0], "bm25, b = 0.75": G[1.5, .75], "bm25, b = 1": G[1.5, 1], "bm25, chosen": cv}
    out = {"average length": L.mean, "median length": sorted(L.len.values())[700], "chosen": chosen, "grid": [[k, b, mean(v)] for (k, b), v in G.items()]}
    arg = {"no": ("no", {}), "divide": ("divide", {}), "bm25, b = 0": ("bm25", dict(b=0)), "bm25, b = 0.75": ("bm25", {}), "bm25, b = 1": ("bm25", dict(b=1))}
    out["length of a good text"] = mean([L.len[n] for _, _, g, _ in Q for n in g])
    for w, v in R.items():
        out[w] = {"good": mean(v), "range": ranges(v)}
        if w in arg:
            a, kw = arg[w]
            tops = [L.rank(q, a, **kw) for _, q, _, _ in Q]
            out[w] |= {"length of the first ten": mean([L.len[n] for t in tops for n in t]), "length of the first": mean([L.len[t[0]] for t in tops]), "first is good": sum(t[0] in g for t, (_, _, g, _) in zip(tops, Q))}
        print(f"{w:16}", {k: v if isinstance(v, int) else v if isinstance(v, tuple) else round(v, 2) for k, v in out[w].items()})
    for a, b in (("no", "divide"), ("no", "bm25, chosen"), ("no", "bm25, b = 0.75"), ("divide", "bm25, b = 0.75"), ("bm25, b = 0", "bm25, b = 0.75")):
        d = [y - x for x, y in zip(R[a], R[b])]
        out[f"{a} -> {b}"] = {"mean": mean(d), "range": ranges(d), "better": sum(x > 0 for x in d), "worse": sum(x < 0 for x in d)}
        print(a, "->", b, out[f"{a} -> {b}"])
    print("chosen", chosen, "best", max(out["grid"], key=lambda g: g[2]))
    for k in KS:
        print(k, [f"{mean(G[k, b]):.2f}" for b in BS])
    # the trap: 100 giants, each glued together from 10 texts by chance; none of them counts as good
    rng = random.Random(7)
    T2 = dict(T)
    for j in range(100):
        T2[2000 + j] = [x for n in rng.sample(sorted(T), 10) for x in T[n]]
    L2 = Library(T2)
    out["giants"] = {"length": mean([L2.len[n] for n in T2 if n >= 2000])}
    for w, (a, kw) in arg.items():
        tops = [L2.rank(q, a, **kw) for _, q, _, _ in Q]
        out["giants"][w] = {"giants in the first ten": mean([sum(n >= 2000 for n in t) for t in tops]), "good": mean([len(set(t) & g) for t, (_, _, g, _) in zip(tops, Q)]), "giant is first": sum(t[0] >= 2000 for t in tops)}
        print("giants", w, out["giants"][w])
    json.dump(out, open("results.json", "w"))
