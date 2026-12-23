"""How good is each way of choosing a version? Every choice is judged on continuations 2 and 3, which no chooser has seen.

python choose.py RESULTS.json
"""
import json
import random
import sys
from itertools import combinations
from statistics import mean

R = json.load(open(sys.argv[1]))
MARK = 2                                                    # index in MARKS: the short trial stops after 8 rounds
names = list(R[0]["versions"])
now = lambda v: v["now"][0]
full = lambda v: v["own"][0]["curve"][-1]
later = lambda v: mean(c["curve"][-1] for c in v["own"][1:])
CHOOSERS = {"best score now": now, "short trial, own material": lambda v: v["own"][0]["curve"][MARK],
            "full trial, shared material": lambda v: v["shared"]["curve"][-1], "full trial, own material": full}

print(f"{len(R)} starting points\n{'version':10}{'now':>7}{'later':>7}{'steps now':>11}{'later':>7}{'shared':>8}")
for n in names:
    v = [r["versions"][n] for r in R]
    print(f"{n:10}{mean(map(now, v)):7.1%}{mean(map(later, v)):7.1%}{mean(x['now'][2] for x in v):11.0%}"
          f"{mean(c['steps'][-1] for x in v for c in x['own'][1:]):7.0%}{mean(x['shared']['curve'][-1] for x in v):8.1%}")

gain = {}
print(f"\n{'chooser':30}{'later':>7}{'best later':>12}   picks")
for c, f in CHOOSERS.items():
    picks = [max(names, key=lambda n: f(r["versions"][n])) for r in R]
    gain[c] = [later(r["versions"][p]) for r, p in zip(R, picks)]
    hit = mean(later(r["versions"][p]) == max(map(later, r["versions"].values())) for r, p in zip(R, picks))
    print(f"{c:30}{mean(gain[c]):7.1%}{hit:12.0%}   {({n: picks.count(n) for n in names})}")
print(f"{'pick at random':30}{mean(later(v) for r in R for v in r['versions'].values()):7.1%}")
print(f"{'perfect (not possible)':30}{mean(max(map(later, r['versions'].values())) for r in R):7.1%}")

rnd = random.Random(1)
for c in list(CHOOSERS)[1:]:
    d = [a - b for a, b in zip(gain[c], gain["best score now"])]
    boot = sorted(mean(rnd.choices(d, k=len(d))) for _ in range(10000))
    print(f"{c} minus best score now: {mean(d):+.1%} (95% range {boot[250]:+.1%} to {boot[9750]:+.1%})")

pairs = [(r["versions"][a], r["versions"][b]) for r in R for a, b in combinations(names, 2)]
for c, f in CHOOSERS.items():
    print(f"pairs in another order later than by {c}: {sum((f(a) - f(b)) * (later(a) - later(b)) < 0 for a, b in pairs)} of {len(pairs)}")
