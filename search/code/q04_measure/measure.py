"""python measure.py: the same searches, measured in five ways, and how many questions a comparison needs. Writes results.json.

  ten      share of good texts in the first ten (precision)
  found    share of all good texts that are in the first ten (recall)
  first    is the very first text good?
  reach    1 / place of the first good text: 1, 1/2, 1/3, ... and 0 if it isn't in the first ten
  order    good texts in the first ten, a good text on place p counts 1 / log2(p + 1), divided by the best possible list (nDCG)
"""
import json
import math
import random
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parent.parent), str(Path(__file__).parent.parent / "q03_length")]
from length import Library, Q, T, ranges

ENGINES = {"no length": ("no", {}), "divide": ("divide", {}), "bm25": ("bm25", {})}
mean = lambda v: sum(v) / len(v)


def measures(r, g):
    hit = [n in g for n in r]
    gain = lambda h: sum(x / math.log2(p + 2) for p, x in enumerate(h))
    return {"ten": sum(hit) / 10, "found": sum(hit) / len(g), "first": int(hit[0]), "reach": next((1 / (p + 1) for p, x in enumerate(hit) if x), 0), "order": gain(hit) / gain([1] * min(10, len(g)))}


if __name__ == "__main__":
    L = Library(T)
    G = [g for _, _, g, _ in Q]
    rank = {e: [L.rank(q, a, **kw) for _, q, _, _ in Q] for e, (a, kw) in ENGINES.items()}
    M = {e: [measures(r, g) for r, g in zip(rank[e], G)] for e in rank}
    names = list(M["bm25"][0])
    out = {"questions": len(Q), "good texts": [len(g) for g in G], "best possible ten": mean([min(10, len(g)) for g in G]) / 10, "fewer than ten good texts": sum(len(g) < 10 for g in G)}
    for e in M:
        out[e] = {m: {"mean": mean([x[m] for x in M[e]]), "range": ranges([x[m] for x in M[e]])} for m in names}
        pl = sorted(next((p + 1 for p, n in enumerate(r) if n in g), 11) for r, g in zip(rank[e], G))
        out[e]["place of the first good text, middle question"] = pl[len(pl) // 2]
        out[e]["no good text in the first ten"] = sum(p == 11 for p in pl)
        print(e, {m: round(out[e][m]["mean"], 3) for m in names}, pl[len(pl) // 2], sum(p == 11 for p in pl))
    for a, b in (("no length", "divide"), ("no length", "bm25"), ("divide", "bm25")):
        out[f"{a} -> {b}"] = {}
        for m in names:
            d = [y[m] - x[m] for x, y in zip(M[a], M[b])]
            out[f"{a} -> {b}"][m] = {"mean": mean(d), "range": ranges(d), "better": sum(x > 0 for x in d), "worse": sum(x < 0 for x in d)}
            print(f"{a} -> {b} {m:6}", {k: v if isinstance(v, int) else v if isinstance(v, tuple) else round(v, 3) for k, v in out[f"{a} -> {b}"][m].items()})
    # with fewer questions (drawn again and again from the 113, a question can come twice): how often does the better search (on all 113) really look better?
    rng = random.Random(5)
    out["fewer questions"] = {}
    for a, b in (("no length", "bm25"), ("no length", "divide")):
        d = [y["ten"] - x["ten"] for x, y in zip(M[a], M[b])]
        rows = []
        for n in (1, 3, 5, 10, 20, 30, 50, 80, 113):
            s = [sum(rng.choices(d, k=n)) for _ in range(20000)]
            rows.append([n, mean([x > 1e-9 for x in s]), mean([abs(x) < 1e-9 for x in s]), mean([x < -1e-9 for x in s])])
        out["fewer questions"][f"{a} -> {b}"] = rows
        print(a, b, [[r[0]] + [round(x, 2) for x in r[1:]] for r in rows])
    # five questions, drawn ten times (the first ten draws of seed 1)
    rng = random.Random(1)
    d = [y["ten"] - x["ten"] for x, y in zip(M["no length"], M["bm25"])]
    out["ten draws of five"] = [round(mean(rng.sample(d, 5)) * 10, 1) for _ in range(10)]
    print(out["ten draws of five"])
    a, b = [1, 1, 1] + [0] * 7, [0] * 7 + [1, 1, 1]
    ms = lambda h: measures([1 if x else -i - 1 for i, x in enumerate(h)], {1}) 
    g = lambda h: sum(x / math.log2(p + 2) for p, x in enumerate(h))
    out["two lists"] = {"top": g(a) / g([1] * 8), "bottom": g(b) / g([1] * 8)}
    print(out["two lists"], {k: out[k] for k in ("best possible ten", "fewer than ten good texts")})
    json.dump(out, open("results.json", "w"))
