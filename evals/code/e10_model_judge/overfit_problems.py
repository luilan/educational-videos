"""Episode 8: overfitting the benchmark (adaptive overfitting). Choosing a prompt by its test score inflates the score.

Qwen2.5-0.5B-Instruct, 40 reasonable prompts: 5 instructions × 8 sets of three solved examples (drawn from a pool of
30 problems written from bench.json's templates with another seed). Every prompt is scored on
  test    100 questions of bench.json (25 of each kind, seed 0), the set we "tune" on
  fresh   200 new questions from the same templates (seed 1): the questions the chosen prompt will meet next
(chat template, examples as earlier turns, greedy, 12 new tokens, first number). Then: the prompt with the best test
score, and how it does on fresh questions; and the expected gap when choosing the best of k prompts (k = 1 … 40, all
subsets estimated by resampling).

    python overfit.py 12      # ~90 min on a CPU → overfit.json
"""
import json
import random
import re
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

import make_bench as mb

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
INSTRUCTIONS = ["Answer with just the number.", "Give only the final number.", "Reply with the answer as a number.",
                "What is the answer? Write only the number.", "Solve it and respond with a single number."]
NUM = re.compile(r"-?\d+")


def problems(seed, n_per_kind):
    r = random.Random(seed)
    out = []
    for kind, f in (("one step", mb.one_step), ("times", mb.times), ("two steps", mb.two_steps), ("distractor", mb.distractor)):
        seen = set()
        while len(seen) < n_per_kind:
            q, a = f(r)
            if q not in seen:
                seen.add(q)
                out.append({"kind": kind, "question": q, "answer": a})
    return out


def first_num(s):
    m = NUM.findall(s)
    return int(m[0]) if m else None


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    bench = json.load(open("bench.json"))
    r = random.Random(0)
    test = []
    for kind in ("one step", "times", "two steps", "distractor"):
        k = [b for b in bench if b["kind"] == kind]
        test += r.sample(k, 25)
    known = {b["question"] for b in bench}
    fresh = [p for p in problems(1, 60) if p["question"] not in known]
    fresh = sum(([p for p in fresh if p["kind"] == k][:50] for k in ("one step", "times", "two steps", "distractor")), [])
    pool = [p for p in problems(2, 10) if p["question"] not in known and p["question"] not in {f["question"] for f in fresh}][:30]
    shot_sets = [r.sample(pool, 3) for _ in range(8)]
    prompts = [(i, s) for i in range(len(INSTRUCTIONS)) for s in range(len(shot_sets))]
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()

    def run(ins, shots, items):
        res = []
        for j in range(0, len(items), 50):
            chunk = items[j:j + 50]
            texts = []
            for b in chunk:
                msgs = []
                for s in shots:
                    msgs += [{"role": "user", "content": f"{s['question']}\n{ins}"}, {"role": "assistant", "content": str(s["answer"])}]
                msgs.append({"role": "user", "content": f"{b['question']}\n{ins}"})
                texts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
            enc = tok(texts, return_tensors="pt", padding=True)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=12, do_sample=False, pad_token_id=tok.eos_token_id)
            res += [first_num(tok.decode(o, skip_special_tokens=True)) == b["answer"] for o, b in zip(g[:, enc.input_ids.shape[1]:], chunk)]
        return res
    out = {"instructions": INSTRUCTIONS, "shot_sets": shot_sets, "test_n": len(test), "fresh_n": len(fresh), "prompts": []}
    t0 = time.time()
    for i, s in prompts:
        rt, rf = run(INSTRUCTIONS[i], shot_sets[s], test), run(INSTRUCTIONS[i], shot_sets[s], fresh)
        out["prompts"].append({"instruction": i, "shots": s, "test": sum(rt) / len(rt), "fresh": sum(rf) / len(rf),
                               "test_right": rt, "fresh_right": rf})
        print(i, s, round(sum(rt) / len(rt), 3), round(sum(rf) / len(rf), 3), f"{time.time() - t0:.0f}s", flush=True)
        json.dump(out, open("overfit.json", "w"), indent=0)
    P = out["prompts"]
    best = max(P, key=lambda p: p["test"])
    out["best"] = {"instruction": best["instruction"], "shots": best["shots"], "test": best["test"], "fresh": best["fresh"]}
    out["mean_fresh"] = sum(p["fresh"] for p in P) / len(P)
    out["mean_test"] = sum(p["test"] for p in P) / len(P)
    rr = random.Random(1)
    curve = []
    for k in (1, 2, 5, 10, 20, 40):
        gaps, tests, freshes = [], [], []
        for _ in range(2000):
            sub = rr.sample(P, k)
            b = max(sub, key=lambda p: (p["test"], rr.random()))
            gaps.append(b["test"] - b["fresh"])
            tests.append(b["test"])
            freshes.append(b["fresh"])
        curve.append({"k": k, "test_of_chosen": sum(tests) / len(tests), "fresh_of_chosen": sum(freshes) / len(freshes),
                      "gap": sum(gaps) / len(gaps)})
    out["best_of_k"] = curve
    json.dump(out, open("overfit.json", "w"), indent=0)
    print(out["best"], out["mean_test"], out["mean_fresh"], curve, flush=True)


if __name__ == "__main__":
    main()
