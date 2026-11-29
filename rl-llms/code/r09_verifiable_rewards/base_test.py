import json, sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from hard_problems import problems, correct
torch.set_num_threads(4)
NAME = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(NAME); tok.padding_side = "left"
m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
qs = problems(48, 12)
p = [tok.apply_chat_template([{"role": "user", "content": q}], add_generation_prompt=True, tokenize=False) for q, _ in qs]
ok, words = [], []
for i in range(0, 48, 16):
    enc = tok(p[i:i+16], return_tensors="pt", padding=True)
    with torch.no_grad():
        g = m.generate(**enc, max_new_tokens=320, do_sample=False, pad_token_id=tok.pad_token_id)
    for t, (q, a) in zip(tok.batch_decode(g[:, enc["input_ids"].shape[1]:], skip_special_tokens=True), qs[i:i+16]):
        ok.append(correct(t, a)); words.append(len(t.split()))
print("greedy accuracy", sum(ok) / len(ok), "mean words", sum(words) / len(words), "max words", max(words))
