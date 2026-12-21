"""Both versions of every puzzle, once each, on a small open model (CPU, greedy). Writes small.json."""
import json

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from puzzles import P

torch.set_num_threads(8)
out = {}
for NAME in ("Qwen/Qwen2.5-0.5B-Instruct",):
    tk = AutoTokenizer.from_pretrained(NAME, padding_side="left")
    m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    jobs = [(n, v, P[n][2 * i], P[n][2 * i + 1]) for n in P for i, v in enumerate(("famous", "changed"))]
    x = tk([tk.apply_chat_template([{"role": "user", "content": j[2]}], tokenize=False, add_generation_prompt=True) for j in jobs], return_tensors="pt", padding=True)
    with torch.no_grad():
        y = m.generate(**x, max_new_tokens=400, do_sample=False, temperature=None, top_p=None, top_k=None, repetition_penalty=1.0)
    out[NAME] = [dict(puzzle=n, version=v, q=q, answer=a, reply=r) for (n, v, q, a), r in zip(jobs, tk.batch_decode(y[:, x["input_ids"].shape[1]:], skip_special_tokens=True))]
json.dump(out, open("small.json", "w"), indent=1, ensure_ascii=False)
