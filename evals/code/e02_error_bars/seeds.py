"""Episode 2: run-to-run noise. Episode 1's sampled direct configuration (temperature 0.7, 24 tokens), 10 seeds.

    python seeds.py 12      # ~10 min on a CPU → seeds.json
"""
import json
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    bench = json.load(open("bench.json"))
    runs = []
    for seed in range(10):
        torch.manual_seed(seed)
        res = []
        for i in range(0, len(bench), 25):
            chunk = bench[i:i + 25]
            texts = [tok.apply_chat_template([{"role": "user", "content": f"{b['question']}\nAnswer with just the number."}],
                                             tokenize=False, add_generation_prompt=True) for b in chunk]
            enc = tok(texts, return_tensors="pt", padding=True)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=24, do_sample=True, temperature=0.7, top_p=1.0, top_k=0,
                                   pad_token_id=tok.eos_token_id)
            res += [tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
        runs.append(res)
        print(seed, flush=True)
    json.dump({"config": "direct | sample T=0.7 | 24 tokens", "runs": runs}, open("seeds.json", "w"), indent=0)


if __name__ == "__main__":
    main()
