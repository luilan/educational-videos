"""python index.py: search in 20 novels, page by page and with an index. Writes results.json.

Work is counted in words that we read: the whole library for the page-by-page search, the entries of the lists for the index. Times are from one thread of our server, in plain Python.
"""
import json
import random
import statistics
import time
from collections import Counter, defaultdict

from books import BOOKS, pages


def build(P):
    """word -> the numbers of its pages, in order"""
    index = defaultdict(list)
    for n, (_, _, w) in enumerate(P):
        for x in set(w):
            index[x].append(n)
    return index


def scan(P, q):
    return [n for n, (_, _, w) in enumerate(P) if all(x in w for x in q)]


def lookup(index, q):
    """Walk through the lists together: pages that are in all of them."""
    lists = sorted((index.get(x, []) for x in q), key=len)
    hits = lists[0]
    for l in lists[1:]:
        out, i, j = [], 0, 0
        while i < len(hits) and j < len(l):
            if hits[i] == l[j]:
                out.append(hits[i]); i += 1; j += 1
            elif hits[i] < l[j]:
                i += 1
            else:
                j += 1
        hits = out
    return hits


def clock(f, *a, n=5):
    t = []
    for _ in range(n):
        s = time.perf_counter(); r = f(*a); t.append(time.perf_counter() - s)
    return r, statistics.median(t)


if __name__ == "__main__":
    P = pages()
    N = sum(len(w) for _, _, w in P)
    index, t_build = clock(build, P, n=3)
    entries = sum(len(l) for l in index.values())
    out = {"books": len(BOOKS), "pages": len(P), "words": N, "different words": len(index), "entries": entries, "build seconds": t_build}
    for q in (["whale"], ["white", "whale"], ["the"], ["the", "whale"], ["sea", "captain"]):
        a, ta = clock(scan, P, q)
        b, tb = clock(lookup, index, q)
        assert a == b
        out[" ".join(q)] = {"pages": len(a), "books": dict(Counter(P[n][0] for n in a)), "list lengths": [len(index[x]) for x in q], "scan seconds": ta, "index seconds": tb}
    rng = random.Random(1)
    Q = [rng.sample(sorted(set(P[rng.randrange(len(P))][2])), 2) for _ in range(300)]   # two words from one page, so there is always a hit
    S, L, E = [], [], []
    for q in Q:
        a, ta = clock(scan, P, q, n=1); b, tb = clock(lookup, index, q, n=1)
        assert a == b
        S.append(ta); L.append(tb); E.append(sum(len(index[x]) for x in q))
    out["300 searches"] = {"scan seconds": statistics.mean(S), "index seconds": statistics.mean(L), "entries read, mean": statistics.mean(E), "entries read, median": statistics.median(E)}
    out["searches until the index pays"] = t_build / (statistics.mean(S) - statistics.mean(L))
    grow = []
    names = list(BOOKS.values())
    for k in (1, 2, 5, 10, 20):   # a growing library
        p = [x for x in P if x[0] in names[:k]]
        ix = build(p)
        q = ["white", "whale"]
        grow.append({"books": k, "pages": len(p), "words": sum(len(x[2]) for x in p), "entries read": sum(len(ix.get(x, [])) for x in q), "hits": len(lookup(ix, q)), "scan seconds": clock(scan, p, q)[1], "index seconds": clock(lookup, ix, q)[1]})
    out["growing"] = grow
    c = Counter(x for _, _, w in P for x in w)
    out["common"] = [(x, n, len(index[x])) for x, n in c.most_common(10)]
    out["words on one page only"] = sum(len(l) == 1 for l in index.values())
    out["example list"] = {x: [(P[n][0], P[n][1]) for n in index[x][:4]] for x in ("whale", "harpoon", "vampire")}
    out["whales"] = {x: len(index.get(x, [])) for x in ("whale", "whales", "whaling", "whaleboat")}
    out["whales, but not whale"] = len(set(index["whales"]) - set(index["whale"]))

    def read(w, q):   # how many words of a page the simple search reads: each word of the question until it is found, one after the other
        n = 0
        for x in q:
            if x not in w:
                return max(n, len(w))
            n = max(n, w.index(x) + 1)
        return n
    out["white whale"]["words read by the scan"] = sum(read(w, ["white", "whale"]) for _, _, w in P)
    # for the pictures: the two lists between page 720 and page 740 of the library (chosen: both words are there several times), and the map of the hits
    out["window"] = {x: [n + 1 for n in index[x] if 720 <= n + 1 <= 740] for x in ("white", "whale")}
    out["map"] = {"first page of each book": [next(i for i, p in enumerate(P) if p[0] == b) for b in BOOKS.values()], "white whale": lookup(index, ["white", "whale"])}
    json.dump(out, open("results.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k in ("white whale", "300 searches", "build seconds", "searches until the index pays", "whales, but not whale")}))
