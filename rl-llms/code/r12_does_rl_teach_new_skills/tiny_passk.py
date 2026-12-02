"""Episode 12, part 1: pass@k on the tiny addition model (episodes 1-2).

The same 1,000 held-out questions, 256 samples each at temperature 1, for episode 1's model (500 worked examples,
base.pt) and the same model after episode 2's REINFORCE (reinforced.pt). pass@k is estimated without bias from the
n = 256 samples (1 - C(n-c, k) / C(n, k)). Also counted: questions no sample ever answered right, and how many
different answers each model gives per question (how much RL narrows the spread).

    python tiny_passk.py      # a few minutes on a CPU → tiny_passk.json
"""
import json
import math
import time

import torch

from arith import TinyGPT, reward, sample, split

N, KS = 256, (1, 2, 4, 8, 16, 32, 64, 128, 256)
MODELS = {"base (episode 1)": "../r01_learning_from_a_grade/base.pt", "after REINFORCE (episode 2)": "../r02_reinforce/reinforced.pt"}


def pass_at_k(n, c, k):
    return 1.0 if n - c < k else 1.0 - math.comb(n - c, k) / math.comb(n, k)


def main():
    torch.set_num_threads(4)
    _, test = split()
    out = {"questions": len(test), "samples": N, "models": {}}
    for name, path in MODELS.items():
        model = TinyGPT()
        model.load_state_dict(torch.load(path))
        model.eval()
        g = torch.Generator().manual_seed(0)
        counts, distinct, t0 = [], [], time.time()
        with torch.no_grad():
            for i in range(0, len(test), 50):
                chunk = test[i:i + 50]
                _, answers, _, qs = sample(model, chunk, n=N, generator=g)
                for j, (a, b) in enumerate(chunk):
                    ans = answers[j * N:(j + 1) * N]
                    counts.append(sum(reward(a, b, x) for x in ans))
                    distinct.append(len(set(ans)))
        out["models"][name] = {"right_per_question": counts, "distinct_answers_mean": sum(distinct) / len(distinct),
                               "pass_at_k": {k: sum(pass_at_k(N, int(c), k) for c in counts) / len(counts) for k in KS},
                               "never_right": sum(c == 0 for c in counts), "seconds": round(time.time() - t0)}
        r = out["models"][name]
        print(name, {k: round(v, 3) for k, v in r["pass_at_k"].items()}, "never right", r["never_right"],
              "distinct", round(r["distinct_answers_mean"], 1), f"{r['seconds']}s", flush=True)
    b, a = (out["models"][m]["right_per_question"] for m in MODELS)
    out["new"] = sum(x == 0 and y > 0 for x, y in zip(b, a))
    out["lost"] = sum(x > 0 and y == 0 for x, y in zip(b, a))
    print("solvable only after RL", out["new"], "solvable only before", out["lost"])
    json.dump(out, open("tiny_passk.json", "w"), indent=1)


if __name__ == "__main__":
    main()
