"""python rank.py: five ways to give points to a text, tested on the 113 open questions. Writes results.json."""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from cranfield import questions, texts, words

T = texts()
TF = {n: Counter(words(w)) for n, (_, w) in T.items()}     # how often each word is in each text
DF = Counter(x for c in TF.values() for x in c)            # in how many texts is a word?
N = len(T)
IDF = {x: math.log(N / DF[x]) for x in DF}
WAYS = {
    "count": lambda tf, x: tf,                              # every time counts one point
    "once": lambda tf, x: 1,                                # a word counts once
    "rare": lambda tf, x: IDF[x],                           # once, but rare words count more
    "count x rare": lambda tf, x: tf * IDF[x],
    "log count x rare": lambda tf, x: (1 + math.log(tf)) * IDF[x],   # the second time adds less than the first
}


def rank(q, f):
    """All texts with at least one word of the question, best first. Equal points: by number."""
    s = {n: sum(f(c[x], x) for x in set(words(q)) if x in c) for n, c in TF.items()}
    return sorted((n for n in s if s[n] > 0), key=lambda n: (-s[n], n))


def measure(f, Q):
    """For each question: is the first text good? how many good ones are in the first ten?"""
    R = [(rank(q, f), g) for _, q, g in Q]
    return [int(r[0] in g) for r, g in R], [len(set(r[:10]) & g) for r, g in R]


def ranges(d, n=10000, seed=2):
    """95% range of a mean, questions drawn again and again"""
    rng = random.Random(seed)
    m = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n)]


if __name__ == "__main__":
    Q = questions()
    out = {"texts": N, "questions": len(Q), "good texts for each question": sum(len(g) for _, _, g in Q) / len(Q)}
    res = {k: measure(f, Q) for k, f in WAYS.items()}
    chance = sum(len(g) for _, _, g in Q) / len(Q) / N
    out["chance"] = {"first": chance, "ten": 10 * chance}
    for k, (a, b) in res.items():
        out[k] = {"first is good": sum(a), "good in the first ten": sum(b) / len(b), "range": ranges(b), "per question": b}
        print(f"{k:18} first good {sum(a):3} of {len(Q)}   in the first ten {sum(b) / len(b):.2f}  {ranges(b)}")
    for a, b in (("count", "once"), ("once", "rare"), ("count", "count x rare"), ("rare", "count x rare"), ("count x rare", "log count x rare"), ("rare", "log count x rare")):
        d = [y - x for x, y in zip(res[a][1], res[b][1])]
        out[f"{a} -> {b}"] = {"mean": sum(d) / len(d), "range": ranges(d), "better": sum(x > 0 for x in d), "worse": sum(x < 0 for x in d)}
        print(a, "->", b, out[f"{a} -> {b}"])
    out["df"] = {x: DF[x] for x in ("the", "of", "what", "a", "in", "flow", "heat", "wing", "slabs", "composite", "conduction", "slipstream")}
    print(out["df"])
    # the example of the video: question 3 (chosen: it has two rare words)
    n3, q3, g3 = next(x for x in Q if x[0] == 3)
    ex = {"question": q3, "good texts": len(g3), "weights": {x: [DF[x], IDF.get(x, 0)] for x in words(q3)}, "ways": {}}
    for k, f in WAYS.items():
        r = rank(q3, f)[:10]
        ex["ways"][k] = {"good": [int(n in g3) for n in r], "first": r[0], "title": T[r[0]][0], "length": sum(TF[r[0]].values()), "words": {x: TF[r[0]][x] for x in words(q3)}}
    out["example"] = ex
    print(json.dumps(ex, indent=0))
    L = {n: sum(c.values()) for n, c in TF.items()}
    out["length of the first text"] = {k: sum(L[rank(q, f)[0]] for _, q, _ in Q) / len(Q) for k, f in WAYS.items()} | {"all texts": sum(L.values()) / N}
    print(out["length of the first text"])
    json.dump(out, open(Path(__file__).parent / "results.json", "w"))
