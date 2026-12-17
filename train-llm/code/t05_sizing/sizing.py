"""Sizing the model: where the parameters and the training memory go, and how fast each shape trains.

    python sizing.py         # writes sizing.json (~5 minutes; run it on an otherwise idle machine)

Three shapes with about the same number of parameters (vocabulary 4,096, context 256, head size 64):
wide-shallow (width 512, 4 layers), balanced (384, 8), narrow-deep (256, 16). For each: parameters by part
(vocabulary table, position table, attention, MLP, norms); the memory for weights, gradients and AdamW's two running
averages (4 numbers of 4 bytes per parameter); the peak memory of a training process (measured in a fresh subprocess:
peak resident memory minus the memory of the same process before the model exists), whose rest is mostly the
activations stored for the backward pass; and tokens per second (batch 16 x 256, 8 threads, 40 s of steps). The number
of steps that fits in 15 minutes is written for train_shapes.sh.
"""
import json
import subprocess
import sys
from pathlib import Path

CHILD = r'''
import json, resource, sys, time, torch
sys.path.insert(0, sys.argv[2])
from model import GPT, Config
torch.set_num_threads(8)
c = Config(**json.loads(sys.argv[1]))
base = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
m = GPT(c); opt = torch.optim.AdamW(m.parameters(), lr=3e-4)
B, T = 16, 256
x = torch.randint(0, c.vocab, (B, T + 1))
for _ in range(2):
    _, loss = m(x[:, :-1], x[:, 1:]); opt.zero_grad(); loss.backward(); opt.step()
peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
steps, t0 = 0, time.perf_counter()
while time.perf_counter() - t0 < 40:
    _, loss = m(x[:, :-1], x[:, 1:]); opt.zero_grad(); loss.backward(); opt.step(); steps += 1
parts = {"vocabulary table": m.tok.weight.numel(), "positions": m.pos.weight.numel(),
         "attention": sum(b.qkv.weight.numel() + b.qkv.bias.numel() + b.proj.weight.numel() + b.proj.bias.numel() for b in m.blocks),
         "MLP": sum(b.fc.weight.numel() + b.fc.bias.numel() + b.out.weight.numel() + b.out.bias.numel() for b in m.blocks),
         "norms": sum(p.numel() for n, p in m.named_parameters() if "ln" in n)}
print(json.dumps({"params": m.n_params(False), "parts": parts, "peak_mb": (peak - base) / 1024,
                  "tokens_per_s": B * T * steps / (time.perf_counter() - t0)}))
'''
SHAPES = {"wide-shallow": dict(d=512, layers=4, heads=8), "balanced": dict(d=384, layers=8, heads=6),
          "narrow-deep": dict(d=256, layers=16, heads=4)}
TL = str(Path(__file__).parent.parent / "tinyllm")
res = {}
for name, cfg in SHAPES.items():
    out = subprocess.run([sys.executable, "-c", CHILD, json.dumps(cfg), TL], capture_output=True, text=True, check=True).stdout
    r = json.loads(out.strip().splitlines()[-1])
    r["config"] = cfg
    r["weights_grads_adam_mb"] = r["params"] * 16 / 1e6
    r["steps_15min"] = int(900 * r["tokens_per_s"] / (16 * 256))
    res[name] = r
    print(f"{name:13s}: {r['params'] / 1e6:.1f}M params ({', '.join(f'{k} {v / 1e6:.2f}M' for k, v in r['parts'].items())}); "
          f"weights+grads+Adam {r['weights_grads_adam_mb']:.0f} MB; peak training memory {r['peak_mb']:.0f} MB; "
          f"{r['tokens_per_s']:,.0f} tokens/s -> {r['steps_15min']} steps in 15 min", flush=True)
json.dump(res, open("sizing.json", "w"), indent=1)
