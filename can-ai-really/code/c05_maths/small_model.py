"""An open model we run ourselves, so we control how it answers: python small_model.py head, then paper. Adds to small.json.

head:  the reply is started for it ("46133 × 81453 =") and it may only write digits, so it has to commit to an answer.
paper: it is asked to work step by step, as on paper, and finish with "Answer:".
"""
import json
import os
import re
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from questions import TIMES

NAME = "Qwen/Qwen3-4B"
torch.set_num_threads(8)
tok = AutoTokenizer.from_pretrained(NAME, padding_side="left")
model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
MODE = sys.argv[1]
rows = [r for r in json.load(open("small.json"))["replies"] if r["mode"] != MODE] if os.path.exists("small.json") else []
DIGITS = [tok.convert_tokens_to_ids(c) for c in "0123456789"] + [tok.eos_token_id]


def run(prompts, n, digits_only=False):
    x = tok(prompts, return_tensors="pt", padding=True)
    with torch.no_grad():
        y = model.generate(**x, max_new_tokens=n, do_sample=False, temperature=None, top_p=None, top_k=None,
                           prefix_allowed_tokens_fn=(lambda i, ids: DIGITS) if digits_only else None)
    return tok.batch_decode(y[:, x.input_ids.shape[1]:], skip_special_tokens=True)


def nums(t):
    return [int(m.replace(",", "")) for m in re.findall(r"\d[\d,]*", re.sub(r"(?<=\d)[  ](?=\d{3}(?!\d))", "", t.replace("{,}", ",").replace("\\,", "")))]


for mode in (MODE,):
    for d in ((2, 3, 4, 5, 6) if mode == "head" else (4,)):
        qs = [t for t in TIMES if t[0] == d]
        ask = [f"What is {a} × {b}?" + ("" if mode == "head" else " Work it out step by step, one digit of the second number at a time, then add up. Finish with a line 'Answer: ' and the number.") for _, a, b, _ in qs]
        ps = [tok.apply_chat_template([{"role": "user", "content": q}], tokenize=False, add_generation_prompt=True, enable_thinking=False) for q in ask]
        if mode == "head":
            ps = [p + f"{a} × {b} = " for p, (_, a, b, _) in zip(ps, qs)]
        t0 = time.time()
        for (_, a, b, c), q, r in zip(qs, ask, run(ps, 24 if mode == "head" else 700, mode == "head")):
            got = nums(r)
            g = (got[0] if mode == "head" else got[-1]) if got else None
            rows.append({"mode": mode, "size": d, "q": q, "answer": c, "got": g, "right": g == c, "reply": r})
        k = [r for r in rows if (r["mode"], r["size"]) == (mode, d)]
        print(mode, d, f"{sum(r['right'] for r in k)}/{len(k)}", f"{time.time() - t0:.0f}s", flush=True)
        json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "model": NAME, "replies": rows}, open("small.json", "w"), indent=1, ensure_ascii=False)
