"""Episode 12: pass@k (Chen et al., "Evaluating Large Language Models Trained on Code", 2021).

Qwen2.5-0.5B-Instruct completes the 30 functions of tasks.py ("Complete this Python function…"). For each task: one
greedy answer, and n = 20 samples at each temperature 0.2, 0.8 and 1.2 (seed 0). Each answer's code runs with the
task's unit tests in a separate Python process (isolated mode, 2 s of CPU, 512 MB, 5 s wall clock, empty working
directory). Then, per temperature:
  pass@k (unbiased)  1 - C(n-c, k) / C(n, k) per task, averaged (c = samples that pass)
  naive              1 - (1 - c/n)^k, which treats the estimated rate as exact; it is biased (low, by Jensen's
                     inequality: (1 - x)^k is convex)
  one draw           pass@k measured by actually drawing k samples once (what a single small run would report),
                     with its spread over 1,000 draws

    python passk.py 12      # ~45 min on a CPU → passk.json
"""
import json
import math
import os
import random
import re
import resource
import subprocess
import sys
import tempfile
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from tasks import TASKS

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
N = 20
TEMPS = [0.2, 0.8, 1.2]


def extract(text, prompt):
    m = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    code = m.group(1) if m else text
    if "def " not in code:
        code = prompt + code
    return code


def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    resource.setrlimit(resource.RLIMIT_AS, (512 * 2 ** 20, 512 * 2 ** 20))


def passes(code, tests):
    prog = code + "\n\n" + "\n".join(f"assert {call} == {want!r}" for call, want in tests) + "\nprint('PASS')\n"
    with tempfile.TemporaryDirectory() as d:
        try:
            p = subprocess.run([sys.executable, "-I", "-c", prog], capture_output=True, text=True, timeout=5, cwd=d,
                               env={"PATH": "/usr/bin:/bin"}, preexec_fn=limits)
        except subprocess.TimeoutExpired:
            return False
    return p.returncode == 0 and p.stdout.strip().endswith("PASS")


def pass_at_k(n, c, k):
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    out = {"n": N, "temperatures": TEMPS, "tasks": []}
    t0 = time.time()
    for name, prompt, tests in TASKS:
        text = tok.apply_chat_template([{"role": "user", "content": "Complete this Python function. Reply with the whole "
                                         f"function in a python code block.\n\n```python\n{prompt}```"}], tokenize=False, add_generation_prompt=True)
        enc = tok(text, return_tensors="pt")
        L = enc.input_ids.shape[1]
        task = {"name": name}
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=200, do_sample=False, pad_token_id=tok.eos_token_id)
        greedy = tok.decode(g[0, L:], skip_special_tokens=True)
        task["greedy_pass"] = passes(extract(greedy, prompt), tests)
        task["greedy_code"] = extract(greedy, prompt)
        for T in TEMPS:
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=200, do_sample=True, temperature=T, top_p=1.0, top_k=0,
                                   num_return_sequences=N, pad_token_id=tok.eos_token_id)
            res = [passes(extract(tok.decode(r[L:], skip_special_tokens=True), prompt), tests) for r in g]
            task[f"T={T}"] = res
        out["tasks"].append(task)
        print(name, task["greedy_pass"], [sum(task[f"T={T}"]) for T in TEMPS], f"{time.time() - t0:.0f}s", flush=True)
        json.dump(out, open("passk.json", "w"), indent=0)
    rng = random.Random(0)
    summary = {"greedy": sum(t["greedy_pass"] for t in out["tasks"]) / len(out["tasks"])}
    for T in TEMPS:
        s = {}
        for k in (1, 2, 5, 10, 20):
            cs = [sum(t[f"T={T}"]) for t in out["tasks"]]
            unb = sum(pass_at_k(N, c, k) for c in cs) / len(cs)
            naive = sum(1 - (1 - c / N) ** k for c in cs) / len(cs)
            draws = sorted(sum(any(rng.sample(t[f"T={T}"], k)) for t in out["tasks"]) / len(out["tasks"]) for _ in range(1000))
            s[k] = {"unbiased": unb, "naive": naive, "one_draw_mean": sum(draws) / len(draws), "one_draw_p5": draws[50], "one_draw_p95": draws[950]}
        summary[f"T={T}"] = s
    out["summary"] = summary
    json.dump(out, open("passk.json", "w"), indent=0)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
