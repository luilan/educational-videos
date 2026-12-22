"""python count.py FILE. Tries until the right step is changed, for the model and for simple rules without a model.
Also: how many earlier runs does counting need? (4,000 made-up workshops, no model)"""
import json
import random
import sys
from statistics import mean

W = json.load(open(sys.argv[1]))


def scores(w):
    def score(i):
        f = {v: [r["failed"] for r in w["runs"] if r["settings"][i] == v] for v in (0, 1)}
        rate = {v: (sum(f[v]) + 0.5) / (len(f[v]) + 1) for v in f}
        return rate[w["now"][i]] - rate[1 - w["now"][i]]
    return [round(score(i), 9) for i in range(8)]


def counting(w):
    s = scores(w)
    return 1 + sum(x > s[w["step"]] for x in s) + (s.count(s[w["step"]]) - 1) / 2      # ties: average place


def simulate(k, n=4000):
    """Counting with k earlier runs: how often is the first try right? (ties: a fair draw)"""
    rng, hit = random.Random(k), 0.0
    for _ in range(n):
        step, bad = rng.randrange(8), rng.randrange(2)
        S = [[rng.randrange(2) for _ in range(8)] for _ in range(k)]
        w = {"step": step, "now": [bad if i == step else rng.randrange(2) for i in range(8)],
             "runs": [{"settings": s, "failed": s[step] == bad or rng.random() < 0.1} for s in S]}
        s = scores(w)
        hit += (s[step] == max(s)) / s.count(max(s))
    return round(100 * hit / n)


def back(w):    # from the sign backwards, then the later steps
    o = list(range(w["sign"], -1, -1)) + list(range(w["sign"] + 1, 8))
    return 1 + o.index(w["step"])


out = {"workshops": len(W), "random order": 4.5}
for c in W[0]["answers"]:
    A = [(w, w["answers"][c]) for w in W]
    ok = [(w, a) for w, a in A if a["order"]]
    t = [1 + a["order"].index(w["step"]) for w, a in ok]
    out[c] = {"answers": len(ok), "mean tries": round(mean(t), 2), "first try right": sum(x == 1 for x in t),
              "within 3": sum(x <= 3 for x in t), "sure (mean)": round(mean(a["sure"] for _, a in ok if a["sure"] is not None), 1),
              "first choices": [sum(a["order"][0] == i for _, a in ok) for i in range(8)]}
    if "sign" in c:
        out[c]["first choice = step with the sign"] = sum(a["order"][0] == w["sign"] for w, a in ok)
for name, f in (("counting", counting), ("back from the sign", back)):
    t = [f(w) for w in W]
    out[name] = {"mean tries": round(mean(t), 2), "first try right": sum(x == 1 for x in t), "within 3": sum(x <= 3 for x in t)}
out["counting, first try right in % by number of runs"] = {k: simulate(k) for k in (0, 1, 2, 4, 6, 8, 12, 16)}
out["true steps"] = [sum(w["step"] == i for w in W) for i in range(8)]
out["sign on the true step"] = sum(w["sign"] == w["step"] for w in W)
print(json.dumps(out, indent=1))
