"""python twenty.py: we test many teas, and none of them works. How often does at least one of them "help"? Writes results.json.

A made-up lab. Every tea gets its own fair experiment: 200 people, a coin decides who drinks it, then a memory test (average 50 words, spread 10).
"Find": the difference is so large that chance alone makes it in fewer than 5 of 100 experiments (two sides). 20,000 labs for each number.
Repair 1: a stricter limit, 5% divided by the number of teas (Bonferroni). Repair 2: test the winner once more, with new people.
"""
import json
from pathlib import Path
from statistics import NormalDist

import numpy as np

N, SPREAD, LABS = 200, 10.0, 20000
SE = SPREAD * np.sqrt(4 / N)                        # the typical error of one difference: 100 people against 100
lim = lambda p: NormalDist().inv_cdf(1 - p / 2)     # the limit for |z|; 200 people are enough for the normal curve


def lab(g, teas, true=(), labs=LABS, people=N):
    """Differences (tea minus no tea) for every lab and tea. `true`: real effects in points of the first teas; the others do nothing."""
    d = g.normal(0, SPREAD * np.sqrt(4 / people), (labs, teas))
    d[:, : len(true)] += true
    return d


if __name__ == "__main__":
    g = np.random.default_rng(7)
    out = {"typical error": SE, "limit in words": {"usual": 1.96 * SE, "strict, 20 teas": lim(.05 / 20) * SE}}
    print({k: v for k, v in out.items()})
    # 1. no tea works
    out["none works"] = {}
    for k in (1, 2, 5, 10, 20, 50, 100):
        d = lab(g, k)
        best = np.abs(d).max(1)
        again = np.abs(lab(g, 1)[:, 0]) > 1.96 * SE
        first = d[np.arange(LABS), np.abs(d).argmax(1)]
        rep = lab(g, 1)[:, 0]
        won = best > 1.96 * SE
        same = won & (np.abs(rep) > 1.96 * SE) & (np.sign(rep) == np.sign(first))
        out["none works"][k] = r = {"at least one": float(won.mean()), "how many on average": float((np.abs(d) > 1.96 * SE).sum(1).mean()), "best difference": float(np.median(best)), "strict": float((best > lim(.05 / k) * SE).mean()),
                                    "winner holds with new people": float(same.sum() / won.sum()), "formula": 1 - .95 ** k}
        print(k, {a: round(b, 3) for a, b in r.items()})
    # 2. one of the twenty teas really helps, by 5 words
    for eff in (5.0,):
        d = lab(g, 20, (eff,))
        z = np.abs(d) / SE
        usual, strict = z > 1.96, z > lim(.05 / 20)
        pick = np.abs(d).argmax(1)
        new = lab(g, 20, (eff,))
        conf = usual & (np.abs(new) > 1.96 * SE) & (np.sign(new) == np.sign(d))
        out["one works"] = {"effect": eff, "usual: finds the real one": float(usual[:, 0].mean()), "usual: false ones": float(usual[:, 1:].sum(1).mean()), "usual: at least one false": float(usual[:, 1:].any(1).mean()),
                            "strict: finds the real one": float(strict[:, 0].mean()), "strict: at least one false": float(strict[:, 1:].any(1).mean()),
                            "test every find again: finds the real one": float(conf[:, 0].mean()), "test every find again: at least one false": float(conf[:, 1:].any(1).mean()),
                            "the best one is the real one": float((pick == 0).mean())}
        print({a: round(b, 3) for a, b in out["one works"].items()})
    # 3. one experiment with one useless tea, but we slice: 20 groups of people (boys, girls, left-handed, born in May, ...). Everybody belongs to half of the groups, at random
    hits = []
    for _ in range(4000):
        a = g.permutation(N) < N // 2
        y = g.normal(50, SPREAD, N)
        G = g.random((20, N)) < .5
        t = []
        for m in G:
            u, v = y[m & a], y[m & ~a]
            t.append(abs(u.mean() - v.mean()) / np.sqrt(u.var(ddof=1) / len(u) + v.var(ddof=1) / len(v)) > 1.984)
        hits.append(any(t))
    out["sliced into 20 groups"] = float(np.mean(hits))
    print("one tea, 20 groups of people:", out["sliced into 20 groups"])
    # the lab in the video: the first of seed 70 (not chosen), and its winner with new people
    g = np.random.default_rng(70)
    d = lab(g, 20, labs=10)
    out["ten labs"] = d.tolist()
    out["again"] = lab(g, 1, labs=10)[:, 0].tolist()
    print("first lab", np.round(d[0], 1), "finds per lab", (np.abs(d) > 1.96 * SE).sum(1), "again", np.round(out["again"], 1))
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
