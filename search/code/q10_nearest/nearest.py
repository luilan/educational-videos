"""OPENBLAS_NUM_THREADS=1 python nearest.py: find the nearest vectors without looking at all of them. Writes results.json.

The library: 19 novels, cut into pieces of 10 words. Each piece is a vector of 100 numbers (word vectors from episode 9, rare words count more).
The questions: 1,000 pieces of the 20th novel (Dracula). For each one we know the true ten nearest pieces, because we compare it with all of them once.

Groups: k-means makes 500 groups, each with a centre. Search: find the nearest centres, and look only at the pieces in these groups.
found = share of the true ten nearest pieces that we still find.   looked at = centres + pieces that we compare, as a share of all pieces.
random = the same with vectors that have no structure at all (every direction is equally likely).
"""
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parent.parent / p) for p in ("", "q01_index", "q03_length", "q04_measure", "q05_endings", "q09_meaning")]
from books import BOOKS, text, words
from meaning import vectors

GROUPS, OPEN, ASK, PIECE = 500, (1, 2, 5, 10, 20, 50, 100), "Dracula", 10
unit = lambda X: X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-9)


def pieces():
    W = {b: words(text(i)) for i, b in BOOKS.items()}
    lib = [(b, k, w[k:k + PIECE]) for b, w in W.items() if b != ASK for k in range(0, len(w) - PIECE + 1, PIECE)]
    ask = [(ASK, k, W[ASK][k:k + PIECE]) for k in range(0, len(W[ASK]) - PIECE + 1, PIECE)]
    V, X = vectors([w for b, w in W.items() if b != ASK])
    n = Counter(x for _, _, w in lib for x in set(w))
    idf = {x: math.log(len(lib) / n[x]) for x in V if n[x]}

    def vec(P):
        out = np.zeros((len(P), X.shape[1]), np.float32)
        for i, (_, _, w) in enumerate(P):
            for x in set(w):
                if x in idf:
                    out[i] += idf[x] * X[V[x]]
        return unit(out)
    return lib, ask, vec(lib), vec(ask)


def groups(X, k=GROUPS, rounds=10, seed=0):
    """k-means with directions: each piece goes to the nearest centre, each centre moves to the middle of its pieces"""
    rng = np.random.default_rng(seed)
    S = X[rng.choice(len(X), 50000, replace=False)]
    C = S[rng.choice(len(S), k, replace=False)].copy()
    for _ in range(rounds):
        g = (S @ C.T).argmax(1)
        for j in range(k):
            if (g == j).any():
                C[j] = S[g == j].mean(0)
        C = unit(C)
    g = np.concatenate([(X[i:i + 20000] @ C.T).argmax(1) for i in range(0, len(X), 20000)])
    return C, [np.flatnonzero(g == j) for j in range(k)], g


def exact(X, q):
    s = X @ q
    t = np.argpartition(-s, 10)[:10]
    return t[np.argsort(-s[t])]


def quick(X, C, L, q, n):
    """X: a list with the vectors of each group, next to each other in memory"""
    o = np.argpartition(-(C @ q), n - 1)[:n]
    ids = np.concatenate([L[j] for j in o])
    s = np.concatenate([X[j] @ q for j in o])
    t = np.argpartition(-s, min(10, len(s) - 1))[:10]
    return ids[t[np.argsort(-s[t])]], len(ids)


def test(X, Q, name):
    C, L, g = groups(X)
    t0 = time.perf_counter(); T = [exact(X, q) for q in Q]; t_all = (time.perf_counter() - t0) / len(Q)
    out = {"pieces": len(X), "questions": len(Q), "seconds for all": t_all, "group size": [int(np.min([len(l) for l in L])), float(np.median([len(l) for l in L])), int(np.max([len(l) for l in L]))], "open": {}}
    near, G = np.argsort(-(Q @ C.T), axis=1), [X[l] for l in L]
    out["the nearest piece is in the nearest group"] = float(np.mean([g[t[0]] == o[0] for t, o in zip(T, near)]))
    for n in OPEN:
        t0 = time.perf_counter(); R = [quick(G, C, L, q, n) for q in Q]; sec = (time.perf_counter() - t0) / len(Q)
        f = [len(set(t) & set(r)) / 10 for t, (r, _) in zip(T, R)]
        loss = [float(np.mean(X[t] @ q) - np.mean(X[r] @ q)) for t, (r, _), q in zip(T, R, Q)]
        out["open"][n] = {"found": float(np.mean(f)), "nearest found": float(np.mean([t[0] in r for t, (r, _) in zip(T, R)])), "looked at": float(np.mean([k + GROUPS for _, k in R]) / len(X)), "seconds": sec, "similarity true": float(np.mean([np.mean(X[t] @ q) for t, q in zip(T, Q)])), "similarity found": float(np.mean([np.mean(X[r] @ q) for (r, _), q in zip(R, Q)])), "questions with nothing found": sum(x == 0 for x in f)}
        print(name, n, {k: round(v, 4) for k, v in out["open"][n].items()})
    print({k: v for k, v in out.items() if k != "open"})
    return out, T, (C, L, G)


if __name__ == "__main__":
    t0 = time.time()
    lib, ask, X, A = pieces()
    rng = np.random.default_rng(10)
    pick = [int(i) for i in rng.choice([i for i in range(len(ask)) if np.linalg.norm(A[i]) > .5], 1000, replace=False)]
    print(len(lib), "pieces", round(time.time() - t0), "s")
    out = {}
    out["novels"], T, (C, L, G) = test(X, A[pick], "novels")
    R = unit(rng.standard_normal((len(X), 100)).astype(np.float32)); RQ = unit(rng.standard_normal((1000, 100)).astype(np.float32))
    out["random"], _, _ = test(R, RQ, "random")
    out["examples"] = []
    for i, t in zip(pick, T):
        q = A[i]; r1, _ = quick(G, C, L, q, 1)
        out["examples"].append({"question": " ".join(ask[i][2]), "true": [lib[t[0]][0], " ".join(lib[t[0]][2]), float(X[t[0]] @ q)], "one group": [lib[r1[0]][0], " ".join(lib[r1[0]][2]), float(X[r1[0]] @ q)], "lost": bool(t[0] != r1[0])})
    out["examples"] = sorted(out["examples"], key=lambda e: -e["true"][2])[:60]
    print(round(time.time() - t0), "s")
    json.dump(out, open("results.json", "w"))
