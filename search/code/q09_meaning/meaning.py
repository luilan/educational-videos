"""python meaning.py: words that appear with the same neighbours get similar vectors. Writes results.json.

Vectors: count which words stand at most 5 places away from a word, keep how much more often that is than chance (PPMI), and press the table down to 100 numbers per word (SVD). Words that come at least 5 times.

  twins      a test with a known truth. 200 words of the 20 novels get an invented twin: on half of the pages (drawn by chance), the word is replaced by the twin. Both mean exactly the same. Is the twin the nearest word?
  flight     113 questions, 1,400 texts. The vector of a text is the mean of its word vectors, rare words count more (IDF). The nearest texts are the result. Vectors only from these 1,400 texts.
The settings were fixed before looking at any result.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import svds

sys.path[:0] = [str(Path(__file__).parent.parent / p) for p in ("", "q01_index", "q03_length", "q04_measure", "q05_endings")]
from books import pages
from cranfield import questions, texts, words
from endings import compare
from length import Library
from measure import measures

mean = lambda v: sum(v) / len(v)


def vectors(docs, window=5, least=5, size=100):
    """docs: lists of words -> ({word: row}, matrix with one vector of length 1 per row)"""
    n = Counter(x for d in docs for x in d)
    V = {x: i for i, x in enumerate(sorted(x for x, k in n.items() if k >= least))}
    a, b = [], []
    for d in docs:
        ids = np.array([V.get(x, -1) for x in d])
        for k in range(1, window + 1):
            p, q = ids[:-k], ids[k:]
            ok = (p >= 0) & (q >= 0)
            a += [p[ok], q[ok]]; b += [q[ok], p[ok]]
    a, b = np.concatenate(a), np.concatenate(b)
    M = csr_matrix((np.ones(len(a)), (a, b)), shape=(len(V), len(V)))
    row, col = np.asarray(M.sum(1)).ravel(), np.asarray(M.sum(0)).ravel() ** .75
    M = M.tocoo()
    v = np.log(M.data * col.sum() / (row[M.row] * col[M.col]))
    P = csr_matrix((np.maximum(v, 0), (M.row, M.col)), shape=M.shape)
    P.eliminate_zeros()
    U, S, _ = svds(P, k=size, random_state=0)
    X = U * np.sqrt(S)
    return V, X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-9)


def nearest(V, X, w, n=8):
    names = list(V)
    s = X @ X[V[w]]
    return [(names[i], round(float(s[i]), 2)) for i in np.argsort(-s) if names[i] != w][:n]


def novels():
    P, out = [w for _, _, w in pages()], {}
    V, X = vectors(P)
    out["words with a vector"] = len(V)
    out["nearest"] = {w: nearest(V, X, w) for w in ("ship", "doctor", "horse", "hot", "good", "brother", "monday", "red", "whale", "beautiful", "carriage", "bread", "london", "began", "money", "old")}
    for w, v in out["nearest"].items():
        print(w, v)
    out["first numbers of carriage"] = [round(float(v), 2) for v in X[V["carriage"]][-3:][::-1]]          # the three strongest directions
    # what stands around "carriage" and "coach"? Words that are near both, and much more often than chance
    n, N = Counter(x for w in P for x in w), sum(map(len, P))
    near = {w: Counter() for w in ("carriage", "coach")}
    for w in P:
        for i, x in enumerate(w):
            if x in near:
                near[x].update(w[max(0, i - 5):i] + w[i + 1:i + 6])
    a, b = near["carriage"], near["coach"]
    lift = lambda c, w, x: c[x] * N / (10 * n[w] * n[x])
    both = sorted((x for x in a if a[x] >= 4 and b[x] >= 4 and min(lift(a, "carriage", x), lift(b, "coach", x)) > 3), key=lambda x: -min(lift(a, "carriage", x), lift(b, "coach", x)))
    out["near carriage and coach"] = [[x, a[x], b[x], round(lift(a, "carriage", x), 1), round(lift(b, "coach", x), 1)] for x in both[:15]]
    print(n["carriage"], n["coach"], out["near carriage and coach"])
    # the invented twins
    rng = random.Random(9)
    out["twins"] = {}
    chosen = {}
    for lo, hi in ((20, 50), (50, 200), (200, 1000), (1000, 10 ** 9)):
        for w in rng.sample(sorted(x for x, k in n.items() if lo <= k < hi and len(x) >= 3), 50):
            chosen[w] = (lo, hi)
    swap = {w: {i for i in range(len(P)) if rng.random() < .5} for w in chosen}
    P2 = [[x + "_twin" if x in swap and i in swap[x] else x for x in w] for i, w in enumerate(P)]
    V2, X2 = vectors(P2)
    names, rows = list(V2), []
    for w, (lo, hi) in chosen.items():
        if w in V2 and w + "_twin" in V2:
            s = X2 @ X2[V2[w]]; s[V2[w]] = -9
            rows.append([w, lo, n[w], int((s > s[V2[w + "_twin"]]).sum()) + 1, names[int(np.argmax(s))]])
    for lo in (20, 50, 200, 1000):
        r = [x for x in rows if x[1] == lo]
        out["twins"][str(lo)] = {"words": len(r), "nearest": sum(x[3] == 1 for x in r), "in the nearest ten": sum(x[3] <= 10 for x in r), "middle place": float(np.median([x[3] for x in r]))}
        print(lo, out["twins"][str(lo)], [(x[0], x[3], x[4]) for x in r][:12])
    out["twin rows"] = rows
    return out


def flight():
    T = {n: words(w) for n, (_, w) in texts().items()}
    Q = [(words(q), g, q) for _, q, g in questions()]
    L = Library(T)
    V, X = vectors(list(T.values()))
    out = {"words with a vector": len(V), "nearest": {w: nearest(V, X, w, 6) for w in ("heat", "wing", "supersonic", "cylinder", "theoretical", "laminar", "aircraft", "buckling")}}
    for w, v in out["nearest"].items():
        print(w, v)

    def vec(w):
        v = sum((L.idf.get(x, 0) * X[V[x]] for x in w if x in V), np.zeros(X.shape[1]))
        return v / max(np.linalg.norm(v), 1e-9)

    ids = sorted(T)
    D = np.array([vec(T[n]) for n in ids])
    R = {"words": [L.rank(sorted(set(q)), "bm25", top=1400) for q, _, _ in Q], "meaning": [[ids[i] for i in np.argsort(-(D @ vec(sorted(set(q)))), kind="stable")] for q, _, _ in Q]}
    M = {k: [measures(r[:10], g) for r, (_, g, _) in zip(v, Q)] for k, v in R.items()}
    for k in M:
        out[k] = {m: mean([x[m] for x in M[k]]) for m in ("ten", "order", "first")}
        print(k, out[k])
    out["words -> meaning"] = {m: compare([x[m] for x in M["words"]], [x[m] for x in M["meaning"]]) for m in ("ten", "order")}
    print(out["words -> meaning"])
    # who finds what, in the first ten
    a = [(set(r[:10]) & g, set(s[:10]) & g) for r, s, (_, g, _) in zip(R["words"], R["meaning"], Q)]
    out["found by"] = {"both": sum(len(x & y) for x, y in a), "only words": sum(len(x - y) for x, y in a), "only meaning": sum(len(y - x) for x, y in a), "nobody": sum(len(g - x - y) for (x, y), (_, g, _) in zip(a, Q))}
    print(out["found by"])
    # good texts that share hardly any word with the question: where does each search put them?
    hard = []
    for (q, g, text), r, s in zip(Q, R["words"], R["meaning"]):
        for n in g:
            common = [x for x in set(q) & set(T[n]) if L.idf[x] > 1]
            if not common:
                hard.append([n, r.index(n) + 1 if n in r else 1401, s.index(n) + 1, text, texts()[n][0]])
    out["no shared word (that is in less than 37% of the texts)"] = {"pairs": len(hard), "all pairs": sum(len(g) for _, g, _ in Q), "middle place, words": float(np.median([h[1] for h in hard])), "middle place, meaning": float(np.median([h[2] for h in hard])), "first ten, words": sum(h[1] <= 10 for h in hard), "first ten, meaning": sum(h[2] <= 10 for h in hard), "first 100, words": sum(h[1] <= 100 for h in hard), "first 100, meaning": sum(h[2] <= 100 for h in hard)}
    print(out["no shared word (that is in less than 37% of the texts)"])
    for h in sorted(hard, key=lambda h: h[2])[:8]:
        print(h)
    out["hard"] = sorted(hard, key=lambda h: h[2])[:8]
    return out


if __name__ == "__main__":
    out = {"flight": flight(), "novels": novels()}
    json.dump(out, open("results.json", "w"))
