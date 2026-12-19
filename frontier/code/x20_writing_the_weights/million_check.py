"""Check the final hand-written model on 1,000,000 random problems (batched greedy decoding).

    python ../million_check.py interpretable_transformers_lib/SlimHeads.py     # from run/
"""
import contextlib
import importlib.util
import io
import json
import sys

import torch

sys.path.insert(0, ".")
import src.task as T  # noqa: E402
from src.eval import autoregressive_generate  # noqa: E402

torch.set_num_threads(8)
spec = importlib.util.spec_from_file_location("m", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
task = T.get_task("addition-five-digits")
model = mod.build_model(task)
g = torch.Generator().manual_seed(12345)
wrong, n = [], 0
for _ in range(100):
    a = torch.randint(0, 100000, (10000,), generator=g); b = torch.randint(0, 100000, (10000,), generator=g)
    prompts = torch.tensor([task.encode(f"{x:05d}+{y:05d}=") for x, y in zip(a.tolist(), b.tolist())])
    out = autoregressive_generate(model, prompts, 6).tolist()
    for x, y, o in zip(a.tolist(), b.tolist(), out):
        if task.decode(o) != f"{x + y:06d}":
            wrong.append(f"{x:05d}+{y:05d}->{task.decode(o)}")
    n += 10000
res = {"model": sys.argv[1], "problems": n, "wrong": len(wrong), "examples": wrong[:10]}
print(json.dumps(res))
json.dump(res, open("million_check.json", "w"), indent=1)
