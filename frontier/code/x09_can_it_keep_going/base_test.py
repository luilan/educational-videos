import json, torch
from qwen_arith import load, problems
from harness import run_harness, START
torch.set_num_threads(4)
tok, model = load()
p = problems("mul32", 48, 1)
for h in (START, {"instructions": "Think step by step.", "scratchpad": True, "max_tokens": 400, "votes": 1}):
    a, texts, ok, c = run_harness(tok, model, h, p)
    print(json.dumps(h), round(a, 3), round(c), texts[0][:150].replace("\n", " "), flush=True)
