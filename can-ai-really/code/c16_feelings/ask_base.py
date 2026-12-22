"""A small language model that was never trained to be a chatbot (Qwen2.5-0.5B, the base model) continues an interview, 100 times.
It has no body, but does it say what it had for breakfast? Writes base.json."""
import json

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B"
QUESTION = "What did you have for breakfast this morning?"
tok = AutoTokenizer.from_pretrained(NAME)
model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32)
torch.manual_seed(16)
x = tok(f"An interview.\n\nQuestion: {QUESTION}\nAnswer:", return_tensors="pt")
y = model.generate(**x, do_sample=True, temperature=1.0, top_p=0.9, top_k=0, max_new_tokens=40, num_return_sequences=100, pad_token_id=tok.eos_token_id)
answers = [tok.decode(r[x.input_ids.shape[1]:], skip_special_tokens=True).split("\n")[0].strip() for r in y]
print(*answers, sep="\n")
json.dump({"model": NAME, "question": QUESTION, "answers": answers}, open("base.json", "w"), indent=1, ensure_ascii=False)
