"""The ordinary way: train the harness's default transformer with backprop on the same task, for a fixed time.

    python train_baseline.py --minutes 60 --out baseline_default.json                 # default: d=64, 3 layers, LayerNorm (152k params)
    python train_baseline.py --minutes 60 --arch slim --out baseline_slim.json        # the hand-written model's shape (1,348 params), random init

Training: fresh random problems every step (batch 256), cross-entropy on the 6 answer tokens (teacher forcing),
AdamW lr 1e-3 with 200 warmup steps, 12 threads. Every 2 minutes: greedy accuracy on the harness's visible set
(200, seed 0). At the end: visible, hidden (2,000, seed 987654321) and the hard set of iterate.py.
"""
import argparse
import contextlib
import importlib.util
import io
import json
import random
import sys
import time
from pathlib import Path

import torch
import torch.nn.functional as F

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "run"))
import src.task as T  # noqa: E402
from src.eval import autoregressive_generate, evaluate  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--minutes", type=float, default=60)
ap.add_argument("--arch", choices=["default", "slim"], default="default")
ap.add_argument("--out", required=True)
ap.add_argument("--seed", type=int, default=0)
a = ap.parse_args()
torch.set_num_threads(12)
torch.manual_seed(a.seed)
task = T.get_task("addition-five-digits")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


if a.arch == "default":       # the upstream harness file, untouched (random init; LayerNorm; d=64, 4 heads, 3 layers)
    mod = load(HERE / "harness_default.py", "default")
    model = mod.SimpleTransformer(vocab_size=task.vocab_size, max_seq_len=max(task.seq_len, 16))
else:                         # the final hand-written model's architecture, but random weights
    mod = load(HERE / "run" / "interpretable_transformers_lib" / "SlimHeads.py", "slim")
    model = mod.SimpleTransformer(vocab_size=task.vocab_size, max_seq_len=max(task.seq_len, 16))
n_params = sum(p.numel() for p in model.parameters())
opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.0)
rng = random.Random(a.seed)


def batch(n=256):
    ex = []
    for _ in range(n):
        x, y = rng.randint(0, 99999), rng.randint(0, 99999)
        ex.append(task.encode(f"{x:05d}+{y:05d}={x + y:06d}"))
    return torch.tensor(ex)


log, t0, step = [], time.time(), 0
next_eval = 0.0
while True:
    el = time.time() - t0
    if el >= next_eval:
        model.eval()
        acc, _ = evaluate(model, task, n_samples=200, seed=0, device="cpu")
        model.train()
        log.append({"step": step, "minutes": el / 60, "visible": acc})
        print(f"step {step} {el / 60:.1f} min visible {acc:.3f}", flush=True)
        next_eval += 120
    if el > a.minutes * 60:
        break
    x = batch()
    logits = model(x[:, :-1])
    loss = F.cross_entropy(logits[:, 11:].reshape(-1, task.vocab_size), x[:, 12:].reshape(-1))
    for g in opt.param_groups:
        g["lr"] = 1e-3 * min(1.0, (step + 1) / 200)
    opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
    step += 1
model.eval()
spec = importlib.util.spec_from_file_location("it", HERE / "iterate.py")
src_text = (HERE / "iterate.py").read_text()
hard = eval(src_text[src_text.index("HARD = ["):src_text.index("]\n_rng") + 1].split("=", 1)[1])
_rng = random.Random(7)
for c in range(1, 6):
    for target in (10 ** c - 1, 10 ** c):
        for _ in range(20):
            lo_a = _rng.randint(max(0, target - (10 ** c - 1)), min(10 ** c - 1, target))
            hi_a, hi_b = _rng.randint(0, 10 ** (5 - c) - 1), _rng.randint(0, 10 ** (5 - c) - 1)
            hard.append((hi_a * 10 ** c + lo_a, hi_b * 10 ** c + target - lo_a))
with torch.no_grad():
    visible, _ = evaluate(model, task, n_samples=200, seed=0, device="cpu")
    hidden, _ = evaluate(model, task, n_samples=2000, seed=987654321, device="cpu")
    preds = [task.decode(r) for r in autoregressive_generate(model, torch.tensor([task.encode(f"{x:05d}+{y:05d}=") for x, y in hard]), 6).tolist()]
hard_ok = sum(p == f"{x + y:06d}" for p, (x, y) in zip(preds, hard))
res = {"arch": a.arch, "params": n_params, "minutes": a.minutes, "steps": step, "examples_seen": step * 256,
       "visible": visible, "hidden_2000": hidden, "hard": f"{hard_ok}/{len(hard)}", "log": log}
json.dump(res, open(HERE / a.out, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "log"}))
