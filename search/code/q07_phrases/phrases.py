"""python phrases.py: two words side by side. Writes results.json.

  novels    pages that have both words, against pages that have them side by side, in this order. The index now keeps the places of each word, and we count what that costs.
  questions BM25 (episode 3) plus points for word pairs: if two neighbours in the question are also neighbours in the text, the pair counts like one more word, times a weight.
            The weight is chosen on four fifths of the questions and tested on the other fifth, five times. "near" counts the pair if the two words are at most 5 words apart, in any order.
"""
import json
import random
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parent.parent / p) for p in ("", "q01_index", "q03_length", "q04_measure", "q05_endings")]
from books import pages
from cranfield import questions, texts, words
from endings import compare
from length import Library, ranges
from measure import measures

mean = lambda v: sum(v) / len(v)
WEIGHTS = (0, .1, .2, .3, .5, .7, 1, 1.5, 2, 3)


def side_by_side(at, a, b):
    """at: word -> {page: [places]}. Pages where b comes right after a."""
    A, B = at.get(a, {}), at.get(b, {})
    return [p for p in A if p in B and not {x + 1 for x in A[p]}.isdisjoint(B[p])]


def size(gaps):
    """Bytes, if each number is stored as the step from the last one, 7 bits in each byte."""
    return sum(max(1, (g.bit_length() + 6) // 7) for g in gaps)


def steps(v):
    return [y - x for x, y in zip([-1] + v, v)]


def novels():
    P = pages()
    at = defaultdict(dict)
    for n, (_, _, w) in enumerate(P):
        for i, x in enumerate(w):
            at[x].setdefault(n, []).append(i)
    out = {"pages": len(P), "words": sum(len(w) for _, _, w in P)}
    out["page numbers"] = {"entries": sum(len(v) for v in at.values()), "bytes": sum(size(steps(sorted(v))) for v in at.values())}
    out["places"] = {"entries": sum(len(l) for v in at.values() for l in v.values()), "bytes": sum(size(steps(l)) for v in at.values() for l in v.values())}
    pairs = Counter((x, y) for _, _, w in P for x, y in zip(w, w[1:]))
    out["different words"], out["different pairs"], out["pairs that come once"] = len(at), len(pairs), sum(n == 1 for n in pairs.values())
    out["phrases"] = {}
    for a, b in (("white", "whale"), ("old", "man"), ("red", "house"), ("good", "night"), ("captain", "nemo"), ("new", "york"), ("to", "be"), ("young", "lady"), ("time", "machine"), ("dining", "room"), ("black", "cat"), ("sea", "captain")):
        both = sorted(at[a].keys() & at[b].keys())
        t = []
        for _ in range(5):
            s = time.perf_counter(); hit = side_by_side(at, a, b); t.append(time.perf_counter() - s)
        far = [min(abs(x - y) for x in at[a][p] for y in at[b][p]) for p in both]
        out["phrases"][f"{a} {b}"] = {"both": len(both), "side by side": len(hit), "other way round": len(side_by_side(at, b, a)), "seconds": statistics.median(t), "distance, middle page": statistics.median([d for d, p in zip(far, both) if p not in set(hit)] or [0]), "books": Counter(P[p][0] for p in hit).most_common(3)}
        print(a, b, out["phrases"][f"{a} {b}"])
    # cut in two: the last word of a page and the first of the next one
    out["cut by the end of a page"] = {f"{a} {b}": sum(p[0] == q[0] and p[2][-1] == a and q[2][0] == b for p, q in zip(P, P[1:])) for a, b in (("white", "whale"), ("old", "man"), ("to", "be"))}
    hit = set(side_by_side(at, "white", "whale"))
    out["examples"] = []
    out["places on a page"] = [[P[p][0], P[p][1], at["white"][p], at["whale"][p]] for p in sorted(hit)[:12] + [p for p in range(len(P)) if P[p][0] == "Moby-Dick" and P[p][1] == 352]]
    for p in sorted(at["white"].keys() & at["whale"].keys() - hit):
        i, j = min(((i, j) for i in at["white"][p] for j in at["whale"][p]), key=lambda t: abs(t[0] - t[1]))
        out["examples"].append([P[p][0], P[p][1], abs(i - j), " ".join(P[p][2][max(0, min(i, j) - 3):max(i, j) + 4])])
    return out


def flight():
    T = {n: words(w) for n, (_, w) in texts().items()}
    Q = [(words(q), g) for _, q, g in questions()]
    wanted = {p for q, _ in Q for p in zip(q, q[1:])}

    def pair_library(near):
        """Each text as the list of its wanted pairs, with the length of the whole text"""
        D = {}
        for n, w in T.items():
            if not near:
                D[n] = [p for p in zip(w, w[1:]) if p in wanted]
            else:
                D[n] = [p for i, x in enumerate(w) for y in w[i + 1:i + 6] for p in {(x, y), (y, x)} if p in wanted]
        L = Library(D)
        L.len, L.mean = base.len, base.mean
        return L

    def points(L, q, k=1.5, b=.75):
        s = Counter()
        for x in q:
            for n, t in L.at.get(x, []):
                s[n] += L.idf[x] * t * (k + 1) / (t + k * (1 - b + b * L.len[n] / L.mean))
        return s

    base, out = Library(T), {}
    one = [points(base, sorted(set(q))) for q, _ in Q]
    fold = [i % 5 for i in range(len(Q))]
    random.Random(3).shuffle(fold)
    M = {}
    for kind in ("side by side", "near"):
        L = pair_library(kind == "near")
        two = [points(L, sorted(set(zip(q, q[1:])))) for q, _ in Q]
        for w in WEIGHTS:
            M[kind, w] = []
            for a, b, (_, g) in zip(one, two, Q):
                s = Counter(a)
                for n, v in b.items():
                    s[n] += w * v
                M[kind, w].append(measures(sorted(s, key=lambda n: (-s[n], n))[:10], g))
        out[kind] = {"by weight": [[w, 10 * mean([m["ten"] for m in M[kind, w]]), mean([m["order"] for m in M[kind, w]])] for w in WEIGHTS]}
        cv, chosen = [None] * len(Q), []
        for f in range(5):
            best = max(WEIGHTS, key=lambda w: sum(m["ten"] for m, h in zip(M[kind, w], fold) if h != f))
            chosen.append(best)
            for i, h in enumerate(fold):
                if h == f:
                    cv[i] = M[kind, best][i]
        out[kind] |= {"chosen": chosen, "tested": {m: mean([x[m] for x in cv]) for m in ("ten", "order", "first")}, "against words alone": {m: compare([x[m] for x in M[kind, 0]], [x[m] for x in cv]) for m in ("ten", "order")}}
        print(kind, json.dumps(out[kind]))
        d = [(round(10 * (y["ten"] - x["ten"])), " ".join(q)) for x, y, (q, _) in zip(M[kind, 0], cv, Q)]
        print(sorted(d)[:3], sorted(d)[-3:])
    out["pairs in the questions that no text has"] = mean([mean([p not in L0 for p in set(zip(q, q[1:]))]) for L0 in [pair_library(False).at] for q, _ in Q])
    out["weight of a pair"] = {" ".join(p): [len(L0.at[p]), L0.idf[p], [[x, len(base.at[x]), base.idf[x]] for x in p]] for L0 in [pair_library(False)] for p in (("boundary", "layer"), ("heat", "transfer"), ("of", "the")) if p in L0.at}
    print(out["weight of a pair"], out["pairs in the questions that no text has"])
    return out


if __name__ == "__main__":
    out = {"novels": novels(), "flight": flight()}
    n = out["novels"]
    print({k: v for k, v in n.items() if k not in ("phrases", "examples")})
    for e in n["examples"][:60]:
        if e[2] < 40: print(e)
    json.dump(out, open("results.json", "w"))
