"""The four versions on a small open model (Qwen2.5-0.5B-Instruct, CPU, greedy decoding). Writes small.json."""
import json, re, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from problems import VERSIONS, make

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
torch.set_num_threads(8)
tk = AutoTokenizer.from_pretrained(NAME, padding_side="left")
m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
P = make()
TAIL = " Work it out step by step, then end with: Answer: <number>"
out = {"model": NAME}
for v in VERSIONS:
    rs = []
    for i in range(0, len(P), 25):
        x = tk([tk.apply_chat_template([{"role": "user", "content": p[v] + TAIL}], tokenize=False, add_generation_prompt=True)
                for p in P[i:i + 25]], return_tensors="pt", padding=True)
        with torch.no_grad():
            y = m.generate(**x, max_new_tokens=400, do_sample=False, temperature=None, top_p=None, top_k=None, repetition_penalty=1.0)
        rs += tk.batch_decode(y[:, x["input_ids"].shape[1]:], skip_special_tokens=True)
    out[v] = []
    for p, r in zip(P, rs):
        n = re.findall(r"\d[\d,]*", r)
        g = int(n[-1].replace(",", "")) if n else None
        out[v].append({"q": p[v], "truth": p["truth"], "reply": r, "ok": g == p["truth"], "naive": g == p["naive"]})
    print(v, sum(r["ok"] for r in out[v]), "/", len(P), " naive", sum(r["naive"] for r in out[v]), flush=True)
json.dump(out, open("small.json", "w"), indent=1, ensure_ascii=False)
