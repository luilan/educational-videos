"""Episode 2: error bars. A score on n questions is an estimate.

Uses episode 1's benchmark (bench.json) and saved outputs (outputs.json, copied from ../e01_what_is_an_eval), scored by
the last number in the output. Then:
  1. 95% intervals for each score: normal approximation p ± 1.96·sqrt(p(1-p)/n), and the bootstrap (10,000
     resamples of the 200 questions).
  2. Two configurations a few points apart: is the difference real? Unpaired interval (as if the two scores came from
     different questions) vs paired bootstrap (resample questions, keep both answers to each question together), and
     the exact McNemar test on the questions where they disagree.
  3. Run-to-run noise: the sampled configuration rerun with 10 seeds (seeds.json, from seeds.py).
  4. How many questions for a given precision, and how often a random benchmark of n questions ranks the two
     configurations the wrong way round.

    python seeds.py 12       # ~10 min on a CPU → seeds.json
    python error_bars.py     # seconds → error_bars.json
"""
import json
import math
import random
import re

NUM = re.compile(r"-?\d[\d,]*")
B = 10000


def last_ok(out, ans):
    n = [int(x.replace(",", "")) for x in NUM.findall(out) if x.replace(",", "").lstrip("-")]
    return bool(n) and n[-1] == ans


def binom_two_sided(k, n):
    """Exact two-sided McNemar p-value: k = smaller discordant count, n = all discordant."""
    if n == 0:
        return 1.0
    p = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def main():
    bench = json.load(open("bench.json"))
    outs = json.load(open("outputs.json"))
    n = len(bench)
    ok = {k: [last_ok(o, b["answer"]) for o, b in zip(v, bench)] for k, v in outs.items()}
    rng = random.Random(0)
    boots = [[rng.randrange(n) for _ in range(n)] for _ in range(B)]
    res = {"n": n, "configs": {}}
    for k, v in ok.items():
        p = sum(v) / n
        se = math.sqrt(p * (1 - p) / n)
        bs = sorted(sum(v[i] for i in idx) / n for idx in boots)
        res["configs"][k] = {"p": p, "se": se, "normal_95": [p - 1.96 * se, p + 1.96 * se], "bootstrap_95": [bs[int(0.025 * B)], bs[int(0.975 * B)]]}
    pairs = [("direct | greedy | 256 tokens", "direct | sample T=0.7 | 256 tokens"),
             ("3-shot | greedy | 256 tokens", "3-shot | sample T=0.7 | 256 tokens"),
             ("steps | greedy | 256 tokens", "steps | sample T=0.7 | 256 tokens"),
             ("direct | greedy | 256 tokens", "3-shot | greedy | 256 tokens")]
    res["pairs"] = []
    for a, b in pairs:
        va, vb = ok[a], ok[b]
        d = (sum(va) - sum(vb)) / n
        se_un = math.sqrt(res["configs"][a]["se"] ** 2 + res["configs"][b]["se"] ** 2)
        diffs = sorted((sum(va[i] for i in idx) - sum(vb[i] for i in idx)) / n for idx in boots)
        only_a = sum(x and not y for x, y in zip(va, vb))
        only_b = sum(y and not x for x, y in zip(va, vb))
        res["pairs"].append({"a": a, "b": b, "diff": d, "unpaired_95": [d - 1.96 * se_un, d + 1.96 * se_un],
                             "paired_95": [diffs[int(0.025 * B)], diffs[int(0.975 * B)]],
                             "only_a_right": only_a, "only_b_right": only_b,
                             "mcnemar_p": binom_two_sided(min(only_a, only_b), only_a + only_b)})
        print(a, "vs", b, round(d, 3), res["pairs"][-1]["unpaired_95"], res["pairs"][-1]["paired_95"], only_a, only_b,
              round(res["pairs"][-1]["mcnemar_p"], 4), flush=True)
    seeds = json.load(open("seeds.json"))
    accs = [sum(last_ok(o, b["answer"]) for o, b in zip(run, bench)) / n for run in seeds["runs"]]
    res["seeds"] = {"config": seeds["config"], "accuracies": accs, "min": min(accs), "max": max(accs),
                    "mean": sum(accs) / len(accs), "sd": (sum((x - sum(accs) / len(accs)) ** 2 for x in accs) / (len(accs) - 1)) ** 0.5}
    print("seeds", [round(x, 3) for x in accs], flush=True)
    # questions needed for a 95% interval of +/- h at the observed accuracy of the 3-shot greedy configuration
    p = res["configs"]["3-shot | greedy | 256 tokens"]["p"]
    res["questions_needed"] = {"p": p, **{f"pm_{h}": math.ceil((1.96 / (h / 100)) ** 2 * p * (1 - p)) for h in (1, 2, 3, 5, 10)}}
    # how often a random benchmark of m questions ranks two configs the wrong way round (bootstrap world)
    a, b = pairs[1]
    va, vb = ok[a], ok[b]
    true_sign = (sum(va) - sum(vb)) > 0
    res["wrong_order"] = {"a": a, "b": b}
    for m in (25, 50, 100, 200, 400, 800):
        wrong = ties = 0
        for _ in range(4000):
            idx = [rng.randrange(n) for _ in range(m)]
            d = sum(va[i] for i in idx) - sum(vb[i] for i in idx)
            if d == 0:
                ties += 1
            elif (d > 0) != true_sign:
                wrong += 1
        res["wrong_order"][str(m)] = {"wrong": wrong / 4000, "tie": ties / 4000}
    print(res["questions_needed"], res["wrong_order"], flush=True)
    json.dump(res, open("error_bars.json", "w"), indent=1)


if __name__ == "__main__":
    main()
