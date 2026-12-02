"""Episode 12: does RL teach new skills?

pass@k on the same 32 held-out problems (episode 9/10's hard word problems), 32 samples per problem at temperature
0.8, for three models: the original Qwen2.5-0.5B-Instruct and the two models trained in episode 10 (outcome and
process rewards; their trained layers are loaded from ../r10_partial_credit/final_*.pt).

pass@k = the chance that at least one of k samples is right, estimated without bias from n = 32 samples with c right:
1 - C(n-c, k) / C(n, k). If RL only makes the model pick answers it could already find, pass@1 rises but pass@32
does not; if it teaches something new, problems that no sample solved before become solvable.

    python passk.py      # ~6 h on a CPU → passk.json
"""
import json
import math
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from steps_problems import check, problems

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
N_PROBLEMS, N_SAMPLES, MAX_NEW, KS = 32, 32, 320, (1, 2, 4, 8, 16, 32)
MODELS = {"original": None, "outcome (episode 10)": "../r10_partial_credit/final_outcome.pt",
          "process (episode 10)": "../r10_partial_credit/final_process.pt"}


def pass_at_k(n, c, k):
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def main():
    torch.set_num_threads(16)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    test = problems(64, 22)[:N_PROBLEMS]
    out = {"problems": N_PROBLEMS, "samples": N_SAMPLES, "max_new_tokens": MAX_NEW, "models": {}}
    for name, path in MODELS.items():
        model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
        if path:
            state = torch.load(path)
            missing = model.load_state_dict(state, strict=False)
            assert not missing.unexpected_keys, missing.unexpected_keys
        t0 = time.time()
        counts = []
        torch.manual_seed(0)
        for q, a, st in test:
            p = tok.apply_chat_template([{"role": "user", "content": q}], add_generation_prompt=True, tokenize=False)
            enc = tok([p] * N_SAMPLES, return_tensors="pt", padding=True)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=MAX_NEW, do_sample=True, temperature=0.8, top_p=None, top_k=None,
                                   pad_token_id=tok.pad_token_id)
            texts = tok.batch_decode(g[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
            counts.append(sum(check(t, a, st)["final"] for t in texts))
        res = {"right_per_problem": counts, "seconds": round(time.time() - t0),
               "pass_at_k": {k: sum(pass_at_k(N_SAMPLES, c, k) for c in counts) / len(counts) for k in KS},
               "solved_by_any_sample": sum(c > 0 for c in counts)}
        out["models"][name] = res
        print(name, res["pass_at_k"], "solved by any sample:", res["solved_by_any_sample"], f"{res['seconds']}s", flush=True)
        json.dump(out, open("passk.json", "w"), indent=1)
        del model
    base = out["models"]["original"]["right_per_problem"]
    for name, res in out["models"].items():
        rc = res["right_per_problem"]
        res["new_problems"] = sum(1 for b, c in zip(base, rc) if b == 0 and c > 0)       # never solved before, solved now
        res["lost_problems"] = sum(1 for b, c in zip(base, rc) if b > 0 and c == 0)
    json.dump(out, open("passk.json", "w"), indent=1)


if __name__ == "__main__":
    main()
