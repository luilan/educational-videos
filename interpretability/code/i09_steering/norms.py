"""How large is position 0's activation? Median norm of the residual stream after layer 12 at position 0 vs the other
positions, over the 48 sentences of steer.py. → norms.json"""
import json
import statistics

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

import steer

torch.set_num_threads(8)
tok = AutoTokenizer.from_pretrained(steer.NAME)
m = AutoModelForCausalLM.from_pretrained(steer.NAME, dtype=torch.float32).eval()
p0, rest = [], []
with torch.no_grad():
    for e, f in steer.PAIRS:
        for t in (e, f):
            h = m(tok(t, return_tensors="pt").input_ids, output_hidden_states=True).hidden_states[steer.LAYER][0]
            p0.append(h[0].norm().item())
            rest += h[1:].norm(dim=-1).tolist()
out = {"position_0_median_norm": statistics.median(p0), "other_positions_median_norm": statistics.median(rest)}
out["ratio"] = out["position_0_median_norm"] / out["other_positions_median_norm"]
print(out)
json.dump(out, open("norms.json", "w"), indent=1)
