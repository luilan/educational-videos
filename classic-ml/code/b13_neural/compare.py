"""python compare.py: all methods on the same rows. Reads network.json and reader_test_*.json, grows the forest again, writes results.json.

The language models answered for 14 whole days of the test weeks and for 600 of the later customers, so every method is scored on these rows (and, where possible, on all test rows).
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE.parent / d) for d in ("", "b03_better_columns", "b05_yes_or_no", "b08_twenty_questions", "b09_ask_a_crowd", "b10_boosting")]
from boost import boost
from columns import guess, last, past, simple, solve, test, weather_by_time
from data import TEST
from forest import forest
from logistic import B as BANK
from logistic import learn, squash
from logistic import table as bank_table
from network import auc
from tree import table

if __name__ == "__main__":
    pool = Pool(6)
    net = json.loads((HERE / "network.json").read_text())
    read = {m: json.loads((HERE / f"reader_test_{m}.json").read_text()) for m in ("haiku", "sonnet")}
    (A, a), (B, b) = table(past), table(test)
    G, sec = {}, {}
    def add(name, f):
        t = time.time()
        G[name] = np.asarray(f())
        sec[name] = time.time() - t
    add("simple guess", lambda: simple(last(past, TEST), test))
    add("simple guess, last 2 weeks", lambda: simple(last(past, TEST, 2), test))
    add("line, better columns", lambda: guess(test, weather_by_time, solve(past, weather_by_time)))
    add("forest", lambda: forest(A, a, B, 200, 6, pool=pool)[0].mean(0))
    add("boosting", lambda: boost(A, a, B, 8, .03, 332)[1][-1])
    G["neural network"], sec["neural network"] = np.array(net["bikes"]["guesses"]), net["bikes"]["seconds"]
    G["forest and network"] = (G["forest"] + G["neural network"]) / 2
    days = sorted({tuple(o["rows"]) for o in read["haiku"] if o["table"] == "bikes"})
    rows = np.array([i for d in days for i in d])
    alone, cost = {}, {}
    for m, R in read.items():
        for how, factor, name in (("last two weeks", 1, m), ("times 1.7", 1.7, m + ", times 1.7")):
            g, one = np.full(len(b), np.nan), []
            for d in days:
                v = [np.array(o["guesses"]) / factor for o in R if o.get("how") == how and tuple(o["rows"]) == d and o["guesses"]]
                g[list(d)] = np.mean(v, 0)
                one += [np.abs(x - b[list(d)]).mean() for x in v]
            G[name], alone[name] = g, float(np.mean(one))
        cost[m] = sum(o.get("cost") or 0 for o in R)
        cost[m + ", one day of bikes"] = float(np.mean([o["cost"] for o in R if o["table"] == "bikes" and o["guesses"]]))
        sec[m] = float(np.mean([o["seconds"] for o in R if o["table"] == "bikes" and o["guesses"]]))
    rng = np.random.default_rng(0)
    D = [np.concatenate([days[i] for i in rng.integers(0, len(days), len(days))]).astype(int) for _ in range(4000)]
    out = {"bikes": {}, "seconds": sec, "one answer alone": alone, "cost in dollars": cost, "days": [str(test[d[0]]["day"]) for d in days]}
    from columns import draws
    full = draws(test)
    for n, g in G.items():
        e = np.abs(g - b)
        d = e - np.abs(G["forest"] - b)
        r = {"14 days": float(e[rows].mean()), "range": np.percentile([e[x].mean() for x in D], [2.5, 97.5]).tolist(), "forest is better by": [float(d[rows].mean()), *np.percentile([d[x].mean() for x in D], [2.5, 97.5]).tolist()]}
        if not np.isnan(e).any():
            r |= {"all test weeks": float(e.mean()), "all: forest is better by": [float(d.mean()), *np.percentile([d[x].mean() for x in full], [2.5, 97.5]).tolist()]}
        out["bikes"][n] = r
        print(f"{n:28} 14 days {r['14 days']:5.1f} {np.round(r['range'], 1)}  forest better by {np.round(r['forest is better by'], 1)}   all {r.get('all test weeks', 0):5.1f} {np.round(r.get('all: forest is better by', 0), 1)}")
    i = days.index(next(d for d in days if test[d[0]]["workday"]))
    out["example day"] = {"day": out["days"][i], "truth": b[list(days[i])].tolist(), **{n: G[n][list(days[i])].tolist() for n in ("forest", "neural network", "haiku", "sonnet")}}
    # the bank
    n, cut, tr = len(BANK), int(.8 * len(BANK)), int(.64 * len(BANK))
    X, y = bank_table(BANK)
    P = {"logistic regression": squash(X[cut:] @ learn(X[:cut], y[:cut])), "neural network": np.array(net["bank"]["guesses"])}
    pick = np.array([i for o in read["haiku"] if o["table"] == "bank" for i in o["rows"]]) - cut
    t = y[cut:]
    for m, R in read.items():
        g = np.full(n - cut, np.nan)
        for o in R:
            if o["table"] == "bank" and o["guesses"]:
                g[np.array(o["rows"]) - cut] = np.array(o["guesses"], float)
        P[m] = g
    print("bank answers missing:", {m: int(np.isnan(P[m][pick]).sum()) for m in read})
    ok = pick[~np.any([np.isnan(P[m][pick]) for m in read], 0)]
    draw = [rng.choice(ok, len(ok)) for _ in range(2000)]
    out["bank"] = {"customers": len(ok), "yes": int(t[ok].sum())}
    for k, g in P.items():
        out["bank"][k] = {"auc": auc(g[ok], t[ok]), "range": np.percentile([auc(g[x], t[x]) for x in draw], [2.5, 97.5]).tolist(), "all": None if np.isnan(g).any() else auc(g, t),
                          "better than logistic by": [auc(g[ok], t[ok]) - auc(P["logistic regression"][ok], t[ok]), *np.percentile([auc(g[x], t[x]) - auc(P["logistic regression"][x], t[x]) for x in draw], [2.5, 97.5]).tolist()]}
        print(k, out["bank"][k])
    print({k: v for k, v in out.items() if k not in ("bikes", "bank", "example day")})
    (HERE / "results.json").write_text(json.dumps(out, indent=1))
