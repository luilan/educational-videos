"""The plan and the budget: how much can one CPU server train?

    pip install -r requirements.txt
    python budget.py         # writes results.json (~10 minutes on a CPU)

Training compute is about 6 x parameters x tokens floating-point operations (2 for the forward pass, 4 for the
backward). We time real training steps (AdamW, batch 16 x 256 tokens, random tokens; the speed doesn't depend on the
text) for four model sizes on 8 threads (we share the machine), measure tokens per second and the achieved FLOP/s, and
turn that into a budget: how many tokens each size can see in a day, and how that compares with the ~20 tokens per
parameter that the Chinchilla paper found compute-optimal.
"""
import json
import sys
import time
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).parent.parent / "tinyllm"))
from model import GPT, Config

torch.set_num_threads(8)
torch.manual_seed(0)
SIZES = {"tiny": Config(d=128, layers=4, heads=4), "small": Config(d=256, layers=6, heads=8),
         "medium": Config(d=384, layers=8, heads=6), "large": Config(d=512, layers=10, heads=8)}
B, T = 16, 256
res = {"batch": B, "ctx": T, "threads": 8, "sizes": {}}
for name, c in SIZES.items():
    m = GPT(c)
    opt = torch.optim.AdamW(m.parameters(), lr=3e-4)
    x = torch.randint(0, c.vocab, (B, T + 1))
    for _ in range(2):                                    # warm-up
        _, loss = m(x[:, :-1], x[:, 1:]); opt.zero_grad(); loss.backward(); opt.step()
    steps, t0 = 0, time.perf_counter()
    while time.perf_counter() - t0 < 60:
        _, loss = m(x[:, :-1], x[:, 1:]); opt.zero_grad(); loss.backward(); opt.step(); steps += 1
    dt = (time.perf_counter() - t0) / steps
    tok_s = B * T / dt
    N, Ntot = m.n_params(), m.n_params(non_embedding=False)
    flops = 6 * Ntot * tok_s
    day = tok_s * 86400
    res["sizes"][name] = {"config": c.dict(), "params_non_embedding": N, "params_total": Ntot, "step_s": dt,
                          "tokens_per_s": tok_s, "achieved_gflops": flops / 1e9, "tokens_per_day": day,
                          "tokens_per_param_per_day": day / Ntot, "chinchilla_tokens": 20 * Ntot,
                          "hours_to_chinchilla": 20 * Ntot / tok_s / 3600}
    r = res["sizes"][name]
    print(f"{name:6s}: {Ntot / 1e6:5.1f}M params ({N / 1e6:4.1f}M non-embedding), {tok_s:7.0f} tokens/s, "
          f"{flops / 1e9:5.1f} GFLOP/s; one day = {day / 1e6:6.0f}M tokens = {day / Ntot:6.0f} tokens per parameter; "
          f"20 tokens/param needs {r['hours_to_chinchilla']:.1f} h", flush=True)
json.dump(res, open("results.json", "w"), indent=1)
