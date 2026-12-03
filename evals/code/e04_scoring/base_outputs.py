"""Episode 4: messier answers to score. The base model Qwen2.5-0.5B (no chat tuning) answers the 200 problems in plain
text, "Question: … / Answer:", greedy, at most 64 new tokens. Base models often keep writing after the answer.

    python base_outputs.py 4      # ~5 min on a CPU → base_outputs.json
"""
import json
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B"


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    bench = json.load(open("bench.json"))
    res = []
    for i in range(0, len(bench), 25):
        enc = tok([f"Question: {b['question']}\nAnswer:" for b in bench[i:i + 25]], return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=64, do_sample=False, pad_token_id=tok.eos_token_id)
        res += [tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
        print(i, flush=True)
    json.dump({"base | plain | 64 tokens": res}, open("base_outputs.json", "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
