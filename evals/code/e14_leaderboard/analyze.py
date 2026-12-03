"""Episode 14: the leaderboard, checked. Reads leaderboard.json (test and fresh questions, formats) and reworded.json.
For every system and question set: the score and a 95% bootstrap interval (10,000 resamples of the questions); the
ranking on each set; the format spread of systems A and B; paired bootstrap intervals for differences on the test.

    python analyze.py      # seconds → analysis.json
"""
import json
import random

NAMES = {"A": "chat model, 3 examples", "B": "base model, 3 examples", "C": "chat model, step by step",
         "E": "A + prompt chosen on the test", "F": "A fine-tuned on the test"}


def boot(v, rng, B=10000):
    n = len(v)
    s = sorted(sum(v[rng.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return [s[int(0.025 * B)], s[int(0.975 * B)]]


def paired(a, b, rng, B=10000):
    n = len(a)
    d = [x - y for x, y in zip(a, b)]
    s = sorted(sum(d[rng.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return sum(d) / n, [s[int(0.025 * B)], s[int(0.975 * B)]]


def main():
    L = json.load(open("leaderboard.json"))
    W = json.load(open("reworded.json"))
    rng = random.Random(0)
    data = {s: {"test": L["systems"][s]["test"], "fresh": L["systems"][s]["fresh"], "reworded": W["systems"][s]} for s in NAMES}
    out = {"names": NAMES, "scores": {}, "rank": {}, "formats": {}, "pairs_test": {}}
    for s, d in data.items():
        out["scores"][s] = {k: {"p": sum(v) / len(v), "ci95": boot(v, rng)} for k, v in d.items()}
    for k in ("test", "fresh", "reworded"):
        out["rank"][k] = sorted(NAMES, key=lambda s: -out["scores"][s][k]["p"])
    for s in ("A", "B"):
        out["formats"][s] = {f: {k: sum(v) / len(v) for k, v in d.items()} for f, d in L["formats"][s].items()}
    for a, b in (("F", "A"), ("E", "A"), ("A", "B"), ("C", "F")):
        out["pairs_test"][f"{a}-{b}"] = {k: paired(data[a][k], data[b][k], rng) for k in ("test", "fresh", "reworded")}
    json.dump(out, open("analysis.json", "w"), indent=1)
    for s in NAMES:
        print(s, {k: (round(100 * v["p"], 1), [round(100 * x, 1) for x in v["ci95"]]) for k, v in out["scores"][s].items()})
    print(out["rank"])
    print(out["formats"])
    print({k: {kk: (round(100 * vv[0], 1), [round(100 * x, 1) for x in vv[1]]) for kk, vv in v.items()} for k, v in out["pairs_test"].items()})


if __name__ == "__main__":
    main()
