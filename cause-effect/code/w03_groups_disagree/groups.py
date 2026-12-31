"""python groups.py: every group says one thing, the total says the opposite. Which one is right? Writes results.json.

1. Penguins: bill length and bill depth of three species (palmerpenguins, CC0, file penguins.csv).
2. Kidney stones, 1986: published counts of two treatments (Charig et al., BMJ 292:879; split by stone size in Julious and Mullee, BMJ 309:1480, 1994).
3. The same table from two made-up worlds. In world 1, the group comes first and decides which treatment you get. In world 2, a coin decides the treatment, and the group comes after it.
   Then we do what only a toy world allows: everybody gets A, everybody gets B.
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
# (treatment, group): (successes, all). Group 0 = small stones, 1 = large stones
T = {("A", 0): (81, 87), ("A", 1): (192, 263), ("B", 0): (234, 270), ("B", 1): (55, 80)}
P = {k: s / n for k, (s, n) in T.items()}
ALL = {t: tuple(T[t, 0][i] + T[t, 1][i] for i in (0, 1)) for t in "AB"}
SHARE0 = {t: T[t, 0][1] / ALL[t][1] for t in "AB"}            # share of group 0 among the A cases, and among the B cases
FIRST = (T["A", 0][1] + T["B", 0][1]) / 700                    # share of group 0 among all
A_IF = {g: T["A", g][1] / (T["A", g][1] + T["B", g][1]) for g in (0, 1)}    # how often a case of group g gets A


def world(kind, n, g, force=None):
    """n cases: is it treatment A, group, success. `force`: everybody gets this treatment."""
    if kind == 1:                                              # group -> treatment, group -> success
        group = (g.random(n) >= FIRST) * 1
        a = g.random(n) < np.where(group == 0, A_IF[0], A_IF[1])
        if force:
            a = np.full(n, force == "A")
    else:                                                      # coin -> treatment -> group -> success
        a = g.random(n) < 0.5
        if force:
            a = np.full(n, force == "A")
        group = (g.random(n) >= np.where(a, SHARE0["A"], SHARE0["B"])) * 1
    p = np.where(a, np.where(group == 0, P["A", 0], P["A", 1]), np.where(group == 0, P["B", 0], P["B", 1]))
    return a, group, g.random(n) < p


def table(a, group, ok):
    r = {}
    for t, m in (("A", a), ("B", ~a)):
        r[t] = {"group 0": float(ok[m & (group == 0)].mean()), "group 1": float(ok[m & (group == 1)].mean()), "total": float(ok[m].mean()), "share of group 0": float((group[m] == 0).mean())}
    return r


def mixed(t):
    """Success if both treatments had the same mix of groups (the mix of all 700)."""
    return FIRST * t["A", 0] + (1 - FIRST) * t["A", 1], FIRST * t["B", 0] + (1 - FIRST) * t["B", 1]


if __name__ == "__main__":
    out = {}
    rows = [(r["species"], float(r["bill_length_mm"]), float(r["bill_depth_mm"])) for r in csv.DictReader(open(HERE / "penguins.csv")) if r["bill_length_mm"] != "NA"]
    x = {s: np.array([r[1:] for r in rows if r[0] == s]) for s in ("Adelie", "Chinstrap", "Gentoo")}
    everyone = np.concatenate(list(x.values()))
    out["penguins"] = {"n": len(rows), "points": {s: v.tolist() for s, v in x.items()}, "r": {"all": float(np.corrcoef(everyone.T)[0, 1])} | {s: float(np.corrcoef(v.T)[0, 1]) for s, v in x.items()},
                       "line": {"all": np.polyfit(*everyone.T, 1).tolist()} | {s: np.polyfit(*v.T, 1).tolist() for s, v in x.items()}, "count": {s: len(v) for s, v in x.items()}}
    print("penguins", len(rows), out["penguins"]["count"], {k: round(v, 2) for k, v in out["penguins"]["r"].items()})
    m = mixed(P)
    out["stones"] = {"counts": {f"{t}{g}": v for (t, g), v in T.items()}, "rates": {f"{t}{g}": v for (t, g), v in P.items()}, "total": {t: s / n for t, (s, n) in ALL.items()}, "share of small": SHARE0, "same mix": dict(zip("AB", m))}
    # how sure are 700 patients? Draw every cell again, 100,000 times
    g = np.random.default_rng(3)
    B = {k: g.binomial(n, s / n, 100000) / n for k, (s, n) in T.items()}
    a, b = mixed(B)
    tot = {t: (B[t, 0] * T[t, 0][1] + B[t, 1] * T[t, 1][1]) / 350 for t in "AB"}
    out["stones"]["A minus B, same mix"] = [float(v) for v in np.percentile(a - b, [2.5, 50, 97.5])]
    out["stones"]["A minus B, total"] = [float(v) for v in np.percentile(tot["A"] - tot["B"], [2.5, 50, 97.5])]
    print("stones", json.dumps(out["stones"], indent=1))
    N = 2_000_000
    for k in (1, 2):
        out[f"world {k}"] = {"table": table(*world(k, N, g)), "everybody": {t: float(world(k, N, g, t)[2].mean()) for t in "AB"}}
        print("world", k, json.dumps(out[f"world {k}"], indent=1))
    (HERE / "results.json").write_text(json.dumps(out))
