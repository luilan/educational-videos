"""Can AI Really Think? Three small tests on a small open chat model (Qwen2.5-0.5B-Instruct), on a CPU.

    python think.py            # writes results.json, ~15 minutes

1. next_word: the model's probabilities for the next word, one step at a time, for one sentence.
2. three_times: the same question asked three times, for a question with one answer and one with many.
3. steps: 200 made-up three-step word problems, answered at once or with the working written out first. Same model, same
   questions, greedy decoding. For the direct answer the reply is started with "The answer is". Reported with a paired comparison (questions only one of the two ways gets right).
"""
import json
import random
import re

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
torch.set_num_threads(8)
tk = AutoTokenizer.from_pretrained(NAME, padding_side="left")
m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()


def ask(prompts, n, sample=False, seed=0, start=""):
    """Chat replies; `start` is put in the model's mouth as the first words of its reply."""
    texts = [tk.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True) + start
             for p in prompts]
    x = tk(texts, return_tensors="pt", padding=True)
    torch.manual_seed(seed)
    kw = dict(do_sample=True, temperature=0.8, top_p=0.95) if sample else dict(do_sample=False, temperature=None,
                                                                              top_p=None, top_k=None)
    with torch.no_grad():
        y = m.generate(**x, max_new_tokens=n, repetition_penalty=1.0, **kw)
    return tk.batch_decode(y[:, x["input_ids"].shape[1]:], skip_special_tokens=True)


res = {"model": NAME}

# 1. one word at a time
text = "The cat sat on the"
ids = tk(text, return_tensors="pt").input_ids
res["next_word"] = []
for _ in range(8):
    with torch.no_grad():
        p = m(ids).logits[0, -1].softmax(-1)
    top = p.topk(5)
    res["next_word"].append({"text": tk.decode(ids[0]), "top": [[tk.decode(i), round(float(v), 4)] for v, i in
                                                              zip(top.values, top.indices)]})
    ids = torch.cat([ids, top.indices[:1][None]], 1)

# 2. three times
res["three_times"] = {q: [ask([q], 60, True, s)[0] for s in range(3)] for q in
                      ("What is the capital of France? Answer in one word.", "Suggest one name for a cat that is afraid of mice. Answer with the name only.")}

# 3. answer at once, or write the working out
rng = random.Random(1)
qs = []
for _ in range(200):
    who = rng.choice(["Anna", "Tom", "Maria", "Ben"]); thing = rng.choice(["apples", "books", "coins", "cards"])
    a, b, c, k = rng.randint(12, 60), rng.randint(11, 40), rng.randint(3, 11), rng.randint(2, 4)
    qs.append((f"{who} has {a} {thing}, buys {b} more, and then gives {c} away. {who} sells all the {thing} that are left "
               f"for {k} euros each. How many euros does {who} get?", (a + b - c) * k))


def number(s, first):
    """The number the reply gives: the first one for a direct answer, the last one after written-out working."""
    n = re.findall(r"\d[\d,]*", s)
    return int(n[0 if first else -1].replace(",", "")) if n else None


out = {}
for way, tail, start, n in (("at_once", " Reply with only the final number.", "The answer is", 8),
                            ("working", " Work it out step by step, then end with: Answer: <number>", "", 320)):
    ans = []
    for i in range(0, 200, 25):
        ans += ask([q + tail for q, _ in qs[i:i + 25]], n, start=start)
    out[way] = [{"q": q, "truth": t, "reply": r, "ok": number(r, way == "at_once") == t} for (q, t), r in zip(qs, ans)]
    print(way, sum(r["ok"] for r in out[way]), "/ 200", flush=True)
A, B = [r["ok"] for r in out["at_once"]], [r["ok"] for r in out["working"]]
res["steps"] = {"at_once": sum(A), "working": sum(B), "only_working": sum(b and not a for a, b in zip(A, B)),
                "only_at_once": sum(a and not b for a, b in zip(A, B)), "answers": out}
json.dump(res, open("results.json", "w"), indent=1, ensure_ascii=False)
