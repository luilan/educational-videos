"""Episode 10, data: free-form answers to judge. Qwen2.5-0.5B-Instruct answers 200 new two-step and distractor
problems (seed 3, same templates as the benchmark) step by step, sampled at temperature 1.0 (seed 0), 256 tokens, so
that a good share of the answers are wrong. Correct = the last number equals the reference (episode 4 checked that
this matches a careful reading on step-by-step answers).

    python answers.py 12      # ~15 min on a CPU → answers.json
"""
import json
import re
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from overfit_problems import problems

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
NUM = re.compile(r"-?\d[\d,]*")


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    items = [p for p in problems(3, 100) if p["kind"] in ("two steps", "distractor")]
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    out = []
    for i in range(0, len(items), 25):
        chunk = items[i:i + 25]
        texts = [tok.apply_chat_template([{"role": "user", "content": f"{b['question']}\nExplain your reasoning briefly, then give the answer."}],
                                         tokenize=False, add_generation_prompt=True) for b in chunk]
        enc = tok(texts, return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=256, do_sample=True, temperature=1.0, top_p=1.0, top_k=0, pad_token_id=tok.eos_token_id)
        for r, b in zip(g[:, enc.input_ids.shape[1]:], chunk):
            a = tok.decode(r, skip_special_tokens=True).strip()
            n = [x for x in NUM.findall(a) if x.replace(",", "").lstrip("-")]
            out.append({"id": len(out), **b, "response": a, "correct": bool(n) and int(n[-1].replace(",", "")) == b["answer"]})
        print(i, flush=True)
    json.dump(out, open("answers.json", "w"), indent=1, ensure_ascii=False)
    print(sum(o["correct"] for o in out) / len(out))


if __name__ == "__main__":
    main()
