"""Episode 3, analysis: which differences between formats and models are real? Exact McNemar tests on the questions
where two runs disagree (episode 2), and the spread of each model's score over the formats. The best-vs-worst and
per-format comparisons are chosen after looking, so they are reported but not trusted; the pre-specified questions
(plain vs chat, averaged over the three labels; instruct vs base, averaged over the six formats with examples) use a
bootstrap over the 200 questions (each question keeps all its formats together).

    python analyze.py      # seconds → analysis.json (needs formats.json)
"""
import json
import math
import random
import re

NUM = re.compile(r"-?\d[\d,]*")


def first_num(s):
    m = [x for x in NUM.findall(s) if x.replace(",", "").lstrip("-")]
    return int(m[0].replace(",", "")) if m else None


def mcnemar(a, b):
    only_a = sum(x and not y for x, y in zip(a, b))
    only_b = sum(y and not x for x, y in zip(a, b))
    n, k = only_a + only_b, min(only_a, only_b)
    p = 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
    return only_a, only_b, p


def main():
    bench = json.load(open("bench.json"))
    F = json.load(open("formats.json"))
    ok = {m: {f: [first_num(o) == b["answer"] for o, b in zip(F["outputs"][m][f], bench)] for f in F["formats"]} for m in F["scores"]}
    res = {"spread": {}, "model_vs_model": [], "within_model": []}
    for m in ok:
        sc = F["scores"][m]
        three = {f: v for f, v in sc.items() if "3 examples" in f}
        res["spread"][m] = {"all": [min(sc.values()), max(sc.values())], "3 examples": [min(three.values()), max(three.values())]}
        lo, hi = min(three, key=three.get), max(three, key=three.get)
        a, b, p = mcnemar(ok[m][hi], ok[m][lo])
        res["within_model"].append({"model": m, "best": hi, "worst": lo, "diff": three[hi] - three[lo], "only_best": a, "only_worst": b, "p": p})
    for f in F["formats"]:
        if "3 examples" not in f:
            continue
        a, b, p = mcnemar(ok["instruct"][f], ok["base"][f])
        res["model_vs_model"].append({"format": f, "instruct": F["scores"]["instruct"][f], "base": F["scores"]["base"][f],
                                      "only_instruct": a, "only_base": b, "p": p})
    # the label effect without examples (plain text): Q:/A: vs Question:/Answer:
    fa, fb = "plain · 0 examples · Q:/A:", "plain · 0 examples · Question:/Answer:"
    a, b, p = mcnemar(ok["instruct"][fa], ok["instruct"][fb])
    res["labels_zero_shot"] = {"a": fa, "b": fb, "score_a": F["scores"]["instruct"][fa], "score_b": F["scores"]["instruct"][fb],
                               "only_a": a, "only_b": b, "p": p, "example_a": F["outputs"]["instruct"][fa][0], "example_b": F["outputs"]["instruct"][fb][0]}
    rng = random.Random(0)
    boots = [[rng.randrange(len(bench)) for _ in bench] for _ in range(10000)]

    def cluster(per_q_a, per_q_b):
        d = [x - y for x, y in zip(per_q_a, per_q_b)]
        mean = sum(d) / len(d)
        bs = sorted(sum(d[i] for i in idx) / len(idx) for idx in boots)
        return {"a": sum(per_q_a) / len(per_q_a), "b": sum(per_q_b) / len(per_q_b), "diff": mean,
                "ci95": [bs[250], bs[9750]]}
    labs = ("Q:/A:", "Question:/Answer:", "Problem:/Solution:")
    res["plain_vs_chat"] = {}
    for m in ok:
        pa = [sum(ok[m][f"plain · 3 examples · {l}"][i] for l in labs) / 3 for i in range(len(bench))]
        pb = [sum(ok[m][f"chat · 3 examples · {l}"][i] for l in labs) / 3 for i in range(len(bench))]
        res["plain_vs_chat"][m] = cluster(pa, pb)
    three = [f for f in F["formats"] if "3 examples" in f]
    res["instruct_vs_base"] = cluster([sum(ok["instruct"][f][i] for f in three) / 6 for i in range(len(bench))],
                                      [sum(ok["base"][f][i] for f in three) / 6 for i in range(len(bench))])
    json.dump(res, open("analysis.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
