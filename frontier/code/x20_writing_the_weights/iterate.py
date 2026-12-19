"""Run one attempt the way the iWSP harness does, then log it for the episode.

    python ../iterate.py NOTE          # from run/: evaluate interpretable_transformer.py, snapshot it, log it
    python ../iterate.py --recheck     # recompute hidden/hard numbers for every logged snapshot

Logs to iterations.jsonl: name, visible accuracy (200 examples, seed 0: the harness's number, the only one used to
decide the next attempt, as in the paper), all parameters, non-zero parameters, accuracy on 2,000 fresh examples (seed
987654321, the paper's hidden set) and on hard cases (15 hand-picked, plus 200 where the lower c columns sum to exactly
10^c - 1 or 10^c: the carry boundary), and the note.
"""
import contextlib
import importlib.util
import io
import json
import random
import shutil
import subprocess
import sys
import time

import torch

sys.path.insert(0, ".")
import src.task as T  # noqa: E402
from src.eval import autoregressive_generate, evaluate  # noqa: E402

TASK = T.get_task("addition-five-digits")
HARD = [(99999, 1), (1, 99999), (99999, 99999), (0, 0), (50000, 50000), (12345, 87655), (9999, 1), (90909, 9091),
        (45678, 54322), (99990, 10), (1, 9), (5, 5), (49999, 50001), (0, 99999), (99999, 0)]
_rng = random.Random(7)
for c in range(1, 6):
    for target in (10 ** c - 1, 10 ** c):
        for _ in range(20):
            lo_a = _rng.randint(max(0, target - (10 ** c - 1)), min(10 ** c - 1, target))
            hi_a, hi_b = _rng.randint(0, 10 ** (5 - c) - 1), _rng.randint(0, 10 ** (5 - c) - 1)
            HARD.append((hi_a * 10 ** c + lo_a, hi_b * 10 ** c + target - lo_a))


def measure(path):
    spec = importlib.util.spec_from_file_location("attempt", path)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    model = mod.build_model(TASK)
    hidden, _ = evaluate(model, TASK, n_samples=2000, seed=987654321, device="cpu")
    prompts = torch.tensor([TASK.encode(f"{a:05d}+{b:05d}=") for a, b in HARD])
    preds = [TASK.decode(r) for r in autoregressive_generate(model, prompts, 6).tolist()]
    fails = [f"{a:05d}+{b:05d}->{p}" for p, (a, b) in zip(preds, HARD) if p != f"{a + b:06d}"]
    return mod, model, {"params": sum(p.numel() for p in model.parameters()),
                        "nonzero": sum(int((p != 0).sum()) for p in model.parameters()),
                        "hidden_2000": hidden, "hard": f"{len(HARD) - len(fails)}/{len(HARD)}", "hard_fail": fails[:8]}


if sys.argv[1:] == ["--recheck"]:
    rows = [json.loads(l) for l in open("iterations.jsonl")]
    for r in rows:
        r.update(measure(f"interpretable_transformers_lib/{r['name']}.py")[2])
        print(r["name"], r["hidden_2000"], r["hard"])
    with open("iterations.jsonl", "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    sys.exit()

note = " ".join(sys.argv[1:])
out = subprocess.run([sys.executable, "interpretable_transformer.py", "--task", "addition-five-digits"], capture_output=True, text=True)
visible = next((float(l.split()[1]) for l in out.stdout.splitlines() if l.startswith("accuracy:")), None)
mod, model, m = measure("interpretable_transformer.py")
rec = {"name": mod.model_shorthand_name, "visible": visible, **m, "note": note,
       "time": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())}
with open("iterations.jsonl", "a") as f:
    f.write(json.dumps(rec) + "\n")
shutil.copy("interpretable_transformer.py", f"interpretable_transformers_lib/{mod.model_shorthand_name}.py")
print(json.dumps(rec))
