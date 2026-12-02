"""How often each base model calls the tool when sampled, and how often those episodes are right.
256 training questions × 8 samples each, temperature 1. → base_sampling.json"""
import json

import torch

import agent_rl as A

torch.set_num_threads(3)
out = {}
for f in ("base.pt", "base_demos300.pt"):
    m = A.TinyGPT()
    m.load_state_dict(torch.load(f))
    m.eval()
    qs = [q for q in A.questions(1, 256) for _ in range(8)]
    rows, w, r, t, c = A.rollout(m, qs, tools=True, gen=torch.Generator().manual_seed(0))
    wc = [x for x, k in zip(r, c) if k > 0]
    out[f] = {"episodes": len(r), "with_calls": sum(k > 0 for k in c), "right_with_calls": sum(wc), "right_overall": sum(r)}
    print(f, out[f])
json.dump(out, open("base_sampling.json", "w"), indent=1)
