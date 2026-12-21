"""The same birth-year and papers questions on a small open model (Qwen2.5-0.5B-Instruct, CPU, greedy). Writes small.json."""
import json

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from ask_claude import PAPERS, TOPICS, UNSURE, YEAR

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
torch.set_num_threads(8)
tk = AutoTokenizer.from_pretrained(NAME, padding_side="left")
m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()


def ask(qs, n):
    out = []
    for i in range(0, len(qs), 20):
        x = tk([tk.apply_chat_template([{"role": "user", "content": q}], tokenize=False, add_generation_prompt=True) for q in qs[i:i + 20]],
               return_tensors="pt", padding=True)
        with torch.no_grad():
            y = m.generate(**x, max_new_tokens=n, do_sample=False, temperature=None, top_p=None, top_k=None, repetition_penalty=1.0)
        out += tk.batch_decode(y[:, x["input_ids"].shape[1]:], skip_special_tokens=True)
    return out


people = [dict(p, level=l) for l, ps in json.load(open("people.json")).items() for p in ps]
out = {"model": NAME}
for key, tpl in (("years", YEAR), ("years_unsure", UNSURE)):
    qs = [tpl.format(p["name"]) for p in people]
    out[key] = [dict(p, q=q, reply=r) for p, q, r in zip(people, qs, ask(qs, 40))]
qs = [PAPERS.format(t) for t in TOPICS]
out["papers"] = [{"topic": t, "q": q, "reply": r} for t, q, r in zip(TOPICS, qs, ask(qs, 500))]
json.dump(out, open("small.json", "w"), indent=1, ensure_ascii=False)
