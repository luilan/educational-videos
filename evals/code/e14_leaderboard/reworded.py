"""Episode 14, part 2: questions in new words. Fresh questions written from the same templates cannot tell learning
the skill from learning the templates, so all systems are also scored on 200 reworded problems: the same four kinds
of arithmetic in five new templates (seed 7), never used for training or choosing. System F is re-created exactly as in
leaderboard.py (same data, seed and training).

    python reworded.py 12      # ~1 h on a CPU → reworded.json
"""
import json
import random
import sys
import time

import torch

from leaderboard import Model, few_shot_chat, few_shot_plain, finetune, score
from make_bench import NAMES, PLURAL, THINGS, a_


def reworded(seed=7, per_kind=50):
    r = random.Random(seed)

    def add():
        n, (t, c) = r.choice(NAMES), r.choice(THINGS)
        a, b = r.randint(12, 89), r.randint(5, 60)
        if r.random() < 0.5:
            return "add", f"{a_(c).capitalize()} holds {a} {t}. {n} puts {b} more {t} into it. How many {t} are in the {c} now?", a + b
        a += b
        return "add", f"There are {a} {t} on a table. {n} takes {b} of them away. How many {t} remain on the table?", a - b

    def times():
        n, (t, c) = r.choice(NAMES), r.choice(THINGS)
        a, b = r.randint(3, 12), r.randint(4, 15)
        return "times", f"{n} has {a} {PLURAL[c]}, and each one contains {b} {t}. What is the total number of {t}?", a * b

    def two():
        n, (t, c) = r.choice(NAMES), r.choice(THINGS)
        a, b, d = r.randint(20, 80), r.randint(5, 40), r.randint(3, 25)
        return "two steps", (f"At the start of the day {n} owned {a} {t}. In the morning {n} bought another {b}, and in the "
                             f"evening {d} were lost. How many {t} did {n} own at the end of the day?"), a + b - d

    def distract():
        n, (t, c) = r.choice(NAMES), r.choice(THINGS)
        a, b, x = r.randint(12, 89), r.randint(5, 60), r.randint(8, 70)
        return "distractor", f"{n} is {x} years old and collects {t}. {n} already has {a} {t} and receives {b} as a gift. How many {t} does {n} have?", a + b
    items = []
    for f in (add, times, two, distract):
        seen = set()
        while len(seen) < per_kind:
            k, q, a = f()
            if q not in seen:
                seen.add(q)
                items.append({"kind": k, "question": q, "answer": a})
    return items


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    items = reworded()
    test = json.load(open("bench.json"))
    res = {"n": len(items), "examples": items[::50], "systems": {}}
    t0 = time.time()
    qi = Model("Qwen/Qwen2.5-0.5B-Instruct")
    res["systems"]["A"] = score(qi.generate([few_shot_chat(qi, b["question"]) for b in items], 12), items)
    res["systems"]["C"] = score(qi.generate([qi.chat([{"role": "user", "content": f"{b['question']}\nThink step by step, then give the final answer."}]) for b in items], 256), items, last=True)
    E = json.load(open("overfit_e08.json"))
    best = max(E["prompts"], key=lambda p: p["test"])
    ins_e, shots_e = E["instructions"][best["instruction"]], [(s["question"], s["answer"]) for s in E["shot_sets"][best["shots"]]]
    res["systems"]["E"] = score(qi.generate([few_shot_chat(qi, b["question"], ins=ins_e, shots=shots_e) for b in items], 12), items)
    print({k: round(sum(v) / len(v), 3) for k, v in res["systems"].items()}, f"{time.time() - t0:.0f}s", flush=True)
    finetune(qi, test, json.load(open("corpus.json"))[:300])
    res["systems"]["F"] = score(qi.generate([few_shot_chat(qi, b["question"]) for b in items], 12), items)
    del qi
    qb = Model("Qwen/Qwen2.5-0.5B")
    res["systems"]["B"] = score(qb.generate([few_shot_plain(b["question"]) for b in items], 12), items)
    print({k: round(sum(v) / len(v), 3) for k, v in res["systems"].items()}, f"{time.time() - t0:.0f}s", flush=True)
    json.dump(res, open("reworded.json", "w"))


if __name__ == "__main__":
    main()
