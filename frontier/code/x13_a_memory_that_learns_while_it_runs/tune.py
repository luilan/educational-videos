"""Tune the delta and neural memories on a different stream (seed 1); results.json reports seed 0. → tune.json"""
import itertools
import json

import torch

from neural_memory import Delta, Neural, make_stream, run

torch.set_num_threads(2)
s = make_stream(seed=1)
out = {"delta": [], "neural": []}
for lr in (0.2, 0.5, 1.0):
    r = run(Delta(lr), s)
    out["delta"].append({"lr": lr, **{k: r[k] for k in ("retention", "adaptation")}})
for hidden, lr, mom, forget in itertools.product((256,), (0.03, 0.1, 0.3), (0.0, 0.5, 0.9), (0.0, 0.0005, 0.002)):
    r = run(Neural(hidden, lr, mom, forget), s)
    out["neural"].append({"hidden": hidden, "lr": lr, "momentum": mom, "forget": forget,
                          **{k: r[k] for k in ("retention", "adaptation")}})
for k in out:
    out[k].sort(key=lambda x: -(x["retention"] + x["adaptation"]))
    print(k, out[k][:4])
json.dump(out, open("tune.json", "w"), indent=1)
