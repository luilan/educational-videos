"""Episode 7: easy, hard and useless questions. Which of the 200 questions tell configurations apart?

Every saved run of the series so far is a "configuration" (a model and a way of prompting it): episode 1's 12 runs
(scored by the last number), episode 3's 24 format × model runs (first number) and episode 4's base-model run ("answer
is" pattern). Configurations scoring under 5% are dropped (they answer almost nothing). That gives a matrix of
correct/incorrect, questions × configurations.
  difficulty      share of configurations that get a question right
  discrimination  correlation between getting the question right and the configuration's total score on the other
                  199 questions (item-rest correlation, as in classical test theory)
Then smaller benchmarks, compared by how well they rank the configurations like the full 200 (Spearman correlation
of the scores):
  top 50            the 50 most discriminating questions
  top 50 by kind    the 12-13 most discriminating questions of each of the 4 kinds
  drop the useless  every question except those almost everyone gets right (>= 90%) or wrong (<= 10%)
  random 50         1,000 random sets of 50
These questions are chosen on the same configurations they then rank, which flatters them; so the choice is repeated
on episode 3's configurations only and judged on the others (episodes 1 and 4).

    python items.py      # seconds → items.json
"""
import json
import random
import re

NUM = re.compile(r"-?\d[\d,]*")


def nums(s):
    return [int(x.replace(",", "")) for x in NUM.findall(s) if x.replace(",", "").lstrip("-")]


def first(o, a):
    n = nums(o)
    return bool(n) and n[0] == a


def last(o, a):
    n = nums(o)
    return bool(n) and n[-1] == a


def answer_is(o, a):
    m = re.search(r"answer is\s*:?\s*\$?(-?\d[\d,]*)", o, re.I)
    return bool(m) and int(m.group(1).replace(",", "")) == a


def corr(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sx = sum((a - mx) ** 2 for a in x) ** 0.5
    sy = sum((b - my) ** 2 for b in y) ** 0.5
    if sx == 0 or sy == 0:
        return 0.0
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(x, y):
    return corr(ranks(x), ranks(y))


def main():
    bench = json.load(open("bench.json"))
    ans = [b["answer"] for b in bench]
    configs = {}
    for k, outs in json.load(open("outputs_e01.json")).items():
        configs[f"e01 · {k}"] = [last(o, a) for o, a in zip(outs, ans)]
    F = json.load(open("formats_e03.json"))
    for m in F["outputs"]:
        for f, outs in F["outputs"][m].items():
            configs[f"e03 · {m} · {f}"] = [first(o, a) for o, a in zip(outs, ans)]
    for k, outs in json.load(open("base_outputs_e04.json")).items():
        configs[f"e04 · {k}"] = [answer_is(o, a) for o, a in zip(outs, ans)]
    all_n = len(configs)
    configs = {k: v for k, v in configs.items() if sum(v) / len(v) >= 0.05}
    names = list(configs)
    M = [[int(configs[c][i]) for c in names] for i in range(len(bench))]          # questions x configurations
    totals = [sum(M[i][j] for i in range(len(bench))) for j in range(len(names))]
    items = []
    for i, b in enumerate(bench):
        row = M[i]
        rest = [totals[j] - row[j] for j in range(len(names))]
        items.append({"id": b["id"], "kind": b["kind"], "question": b["question"], "difficulty": sum(row) / len(row),
                      "discrimination": corr(row, rest)})
    full = [t / len(bench) for t in totals]

    def score_on(ids):
        return [sum(M[i][j] for i in ids) / len(ids) for j in range(len(names))]
    top50 = sorted(range(len(bench)), key=lambda i: -items[i]["discrimination"])[:50]
    by_kind_ids = {}
    for i, b in enumerate(bench):
        by_kind_ids.setdefault(b["kind"], []).append(i)
    strat = []
    for k, ids in by_kind_ids.items():
        strat += sorted(ids, key=lambda i: -items[i]["discrimination"])[:13 if len(strat) < 26 else 12]
    useful = [i for i in range(len(bench)) if 0.1 < items[i]["difficulty"] < 0.9]
    rng = random.Random(0)
    rand = sorted(spearman(score_on(rng.sample(range(len(bench)), 50)), full) for _ in range(1000))
    by_kind = {}
    for it in items:
        k = by_kind.setdefault(it["kind"], {"difficulty": [], "discrimination": []})
        k["difficulty"].append(it["difficulty"])
        k["discrimination"].append(it["discrimination"])
    res = {"configurations_total": all_n, "configurations_used": len(names), "configurations": dict(zip(names, full)),
           "items": items,
           "all_right": sum(it["difficulty"] == 1 for it in items), "all_wrong": sum(it["difficulty"] == 0 for it in items),
           "over_90": sum(it["difficulty"] >= 0.9 for it in items), "under_10": sum(it["difficulty"] <= 0.1 for it in items),
           "negative_discrimination": sum(it["discrimination"] < 0 for it in items),
           "by_kind": {k: {"difficulty": sum(v["difficulty"]) / len(v["difficulty"]), "discrimination": sum(v["discrimination"]) / len(v["discrimination"])} for k, v in by_kind.items()},
           "top50_spearman": spearman(score_on(top50), full), "top50_ids": [bench[i]["id"] for i in top50],
           "top50_by_kind_spearman": spearman(score_on(strat), full), "top50_by_kind_n": len(strat),
           "useful_n": len(useful), "useful_spearman": spearman(score_on(useful), full),
           "random50_spearman": {"mean": sum(rand) / len(rand), "p5": rand[50], "p95": rand[950], "min": rand[0]},
           "top50_kinds": {k: sum(1 for i in top50 if bench[i]["kind"] == k) for k in by_kind}}
    # held out: choose questions on episode 3's configurations, judge the ranking of the others
    sel = [j for j, c in enumerate(names) if c.startswith("e03")]
    test = [j for j, c in enumerate(names) if not c.startswith("e03")]
    tot_sel = [sum(M[i][j] for j in sel) for i in range(len(bench))]

    def item_stats(i):
        row = [M[i][j] for j in sel]
        rest = [sum(M[k][j] for k in range(len(bench))) - M[i][j] for j in sel]
        return sum(row) / len(row), corr(row, rest)
    st = [item_stats(i) for i in range(len(bench))]
    full_t = [sum(M[i][j] for i in range(len(bench))) / len(bench) for j in test]

    def score_t(ids):
        return [sum(M[i][j] for i in ids) / len(ids) for j in test]
    top_h = sorted(range(len(bench)), key=lambda i: -st[i][1])[:50]
    strat_h = []
    for k, ids in by_kind_ids.items():
        strat_h += sorted(ids, key=lambda i: -st[i][1])[:13 if len(strat_h) < 26 else 12]
    useful_h = [i for i in range(len(bench)) if 0.1 < st[i][0] < 0.9]
    rand_h = sorted(spearman(score_t(rng.sample(range(len(bench)), 50)), full_t) for _ in range(1000))
    res["held_out"] = {"chosen_on": len(sel), "judged_on": len(test), "top50": spearman(score_t(top_h), full_t),
                       "top50_by_kind": spearman(score_t(strat_h), full_t), "useful_n": len(useful_h),
                       "useful": spearman(score_t(useful_h), full_t),
                       "random50": {"mean": sum(rand_h) / len(rand_h), "p5": rand_h[50], "p95": rand_h[950]}}
    json.dump(res, open("items.json", "w"), indent=1)
    print({k: v for k, v in res.items() if k not in ("items", "configurations", "top50_ids")})


if __name__ == "__main__":
    main()
