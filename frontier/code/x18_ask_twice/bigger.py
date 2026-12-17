"""Ask twice, on a bigger model: the frozen once-vs-twice comparison of echo.py with Qwen3-4B (thinking off).

    python bigger.py         # writes results_4b.json (~1-2 hours on a CPU)
    python bigger.py qfirst  # adds the question-first test to results_4b.json (~20 minutes)

The question-first test writes the message once, with the question line before the list: if the gain of the doubled
prompt comes from reading the list after knowing the question, this single copy should recover it.

Same 300 test lists as echo.py (seed 999). The Echo paper (arXiv 2612.10980) used Qwen3.5-4B; Qwen3-4B is the closest
model we have locally. No students are trained here: too slow for a 4B model on our CPU.
"""
import json
import random
import re

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.set_num_threads(12)
NAME = "Qwen/Qwen3-4B"
src = open("echo.py").read()
exec(src[src.index("POOL = "):src.index("tok = AutoTokenizer")])           # the same name pool
exec(src[src.index("def item("):src.index("def prompt(")])                 # the same task generator
tok = AutoTokenizer.from_pretrained(NAME); tok.padding_side = "left"


def prompt(msg, copies=1):
    if copies == "qfirst":
        names, question = msg.split("\n")
        user = question + "\n" + names
    else:
        user = "\n\n".join([msg] * copies)
    return tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True,
                                   enable_thinking=False)


def number(t):
    m = re.findall(r"Answer:\s*(\d+)", t)
    return int(m[-1]) if m else None


rng = random.Random(0)
_ = [item(rng) for _ in range(1000)]                 # skip the training lists, as in echo.py
rng = random.Random(999)
test = [item(rng) for _ in range(300)]
import sys
model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
variants = ["qfirst"] if sys.argv[1:] == ["qfirst"] else [1, 2]
res = json.load(open("results_4b.json")) if variants == ["qfirst"] else {"model": NAME, "n_test": len(test)}
label = {1: "once", 2: "twice", "qfirst": "question_first"}
for copies in variants:
    outs = []
    for i in range(0, len(test), 16):
        x = tok([prompt(t["msg"], copies) for t in test[i:i + 16]], return_tensors="pt", padding=True)
        with torch.no_grad():
            o = model.generate(**x, max_new_tokens=48, do_sample=False, temperature=None, top_p=None, top_k=None,
                               pad_token_id=tok.eos_token_id)
        outs += tok.batch_decode(o[:, x.input_ids.shape[1]:], skip_special_tokens=True)
        print(f"{label[copies]}: {len(outs)}/{len(test)}", flush=True)
    acc = float(np.mean([number(o) == t["a"] for o, t in zip(outs, test)]))
    res[f"acc_{label[copies]}"] = acc
    res[f"sample_{label[copies]}"] = outs[:3]
    print(f"Qwen3-4B, {label[copies].replace('_', ' ')}: {acc * 100:.1f}%", flush=True)
json.dump(res, open("results_4b.json", "w"), indent=1)
