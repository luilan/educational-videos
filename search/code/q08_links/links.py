"""python links.py: a page is important if important pages link to it (PageRank), on a toy web where we know the truth. Writes results.json.

The toy web (made up): 1,000 pages, each with a hidden quality between 0 and 1. Each page links to 1-19 others.
For each link, the author is careful with a chance equal to the quality of the own page: then they look at 5 pages and link to the best one. Otherwise they link to any page.
So good pages link to good pages more often. That's our assumption, and we also test a web without it ("nobody is careful").

A walker starts somewhere, and follows a random link on each page; in 15% of the steps, the walker jumps to any page instead. Score of a page = share of the time that the walker is there.
The question: of the 50 pages with the highest score, how many belong to the 50 best pages?

The cheat: a page from the worst tenth makes new pages that all link to it (a link farm), or buys one link from the page with the highest score.
The defence: the walker never jumps to any page, only to 20 pages that a person has checked (drawn by chance from the 100 best).
"""
import json
import random
from pathlib import Path

import numpy as np

N, TOP, D = 1000, 50, .85
mean = lambda v: float(np.mean(v))


def web(rng, careful=True, power=1, links=None):
    q = [rng.random() ** power for _ in range(N)]
    L = []
    for i in range(N):
        t = set()
        for _ in range(links or rng.randint(1, 19)):
            c = [rng.randrange(N) for _ in range(5)]
            j = max(c, key=lambda x: q[x]) if careful and rng.random() < q[i] else c[0]
            if j != i:
                t.add(j)
        L.append(sorted(t))
    return q, L


def count(L):
    s = np.zeros(len(L))
    for t in L:
        for j in t:
            s[j] += 1
    return s


def pagerank(L, start=None, rounds=100):
    n = len(L)
    a = np.array([i for i, t in enumerate(L) for _ in t]); b = np.array([j for t in L for j in t])
    share = np.array([1 / len(t) for t in L for _ in t])
    jump = np.full(n, 1 / n) if start is None else np.bincount(start, minlength=n) / len(start)
    dead = np.array([not t for t in L])
    r = jump.copy()
    for _ in range(rounds):
        r = D * (np.bincount(b, r[a] * share, n) + r[dead].sum() * jump) + (1 - D) * jump
    return r


def place(s, i):
    """1 = the highest score"""
    return int((s > s[i]).sum()) + 1


def found(s, q):
    best = set(np.argsort(q)[::-1][:TOP])
    return len(best & set(np.argsort(-s, kind="stable")[:TOP].tolist()))


if __name__ == "__main__":
    out = {"runs": {}, "farm": {}}
    R = {k: [] for k in ("count", "pagerank", "trusted", "count, nobody careful", "pagerank, nobody careful")}
    F = {}
    for seed in range(20):
        rng = random.Random(seed)
        q, L = web(rng)
        known = rng.sample(np.argsort(q)[::-1][:100].tolist(), 20)
        s = {"count": count(L), "pagerank": pagerank(L), "trusted": pagerank(L, known)}
        for k in s:
            R[k].append(found(s[k], q))
        q0, L0 = web(rng, careful=False)
        R["count, nobody careful"].append(found(count(L0), q0)); R["pagerank, nobody careful"].append(found(pagerank(L0), q0))
        cheat = rng.choice(np.argsort(q)[:100].tolist())
        for farm in (0, 10, 30, 100, 300, 1000):
            L2 = [list(t) for t in L] + [[cheat] for _ in range(farm)]
            for k, v in (("count", count(L2)), ("pagerank", pagerank(L2)), ("trusted", pagerank(L2, known))):
                F.setdefault((k, farm), []).append(place(v, cheat))
        L3 = [list(t) for t in L]
        L3[int(np.argmax(s["pagerank"]))].append(cheat)
        for k, v in (("count", count(L3)), ("pagerank", pagerank(L3)), ("trusted", pagerank(L3, known))):
            F.setdefault((k, "one bought link"), []).append(place(v, cheat))
    for k, v in R.items():
        out["runs"][k] = {"mean": mean(v), "all": v}
        print(f"{k:28} {mean(v):5.1f} of {TOP}", sorted(v))
    # why does counting win? Two other webs, tried after seeing the first result
    out["other webs"] = {}
    for name, kw in (("every page has 10 links", dict(links=10)), ("many careless pages (quality to the power of 3)", dict(power=3)), ("both", dict(links=10, power=3))):
        a, b = [], []
        for seed in range(20):
            q, L = web(random.Random(100 + seed), **kw)
            a.append(found(count(L), q)); b.append(found(pagerank(L), q))
        out["other webs"][name] = {"count": mean(a), "pagerank": mean(b), "pagerank better": sum(y > x for x, y in zip(a, b)), "worse": sum(y < x for x, y in zip(a, b))}
        print(name, out["other webs"][name])
    # how much does one link give? The same page, 1 link or 19 links on the page that links to it
    q, L = web(random.Random(0))
    r0 = pagerank(L)
    out["one link gives"] = {str(k): mean([D * r0[i] / len(t) * N for i, t in enumerate(L) if len(t) == k]) for k in (1, 2, 5, 10, 18)}
    print(out["one link gives"])
    d = [b - a for a, b in zip(R["count"], R["pagerank"])]
    out["pagerank - count"] = {"mean": mean(d), "better": sum(x > 0 for x in d), "worse": sum(x < 0 for x in d)}
    print(out["pagerank - count"])
    for (k, f), v in F.items():
        out["farm"].setdefault(k, {})[str(f)] = {"middle": float(np.median(v)), "all": v}
        print(f"{k:9} farm {f!s:16} place (middle of 20 webs) {np.median(v):6.1f}", sorted(v))
    # a very small web for the video, and a real walk on it
    names, small = "ABCDE", {"A": "B", "B": "CA", "C": "B", "D": "BE", "E": "D"}
    S = [[names.index(x) for x in small[n]] for n in names]
    r = pagerank(S)
    rng, at, seen, steps = random.Random(1), 0, [0] * 5, 100000
    for _ in range(steps):
        at = rng.choice(S[at]) if rng.random() < D else rng.randrange(5)
        seen[at] += 1
    out["small"] = {"links": small, "count": count(S).tolist(), "score": r.tolist(), "walk": [x / steps for x in seen], "rounds": [pagerank(S, rounds=k).tolist() for k in range(8)]}
    print(out["small"])
    json.dump(out, open("results.json", "w"))
