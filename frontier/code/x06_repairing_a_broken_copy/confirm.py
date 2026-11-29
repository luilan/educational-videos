"""Episode 6: score the intact, damaged and repaired models on 1,000 fresh problems (seed 3, as in episode 5).
Each repaired model is rebuilt from its logged kept edits.   python confirm.py   (~1 h) → confirm.json"""
import json

import torch

from qwen_arith import accuracy, load, problems
from self_rewrite import apply, damage

CASES = [("intact", None, None), ("damaged (noise 3x)", 3.0, None), ("damaged, repaired by itself", 3.0, "run_diagnose.json"),
         ("damaged, repaired by an intact copy", 3.0, "run_external.json"), ("damaged, random edits", 3.0, "run_random.json"),
         ("mildly damaged (noise 1x)", 1.0, None), ("mildly damaged, repaired by itself", 1.0, "run_mild.json")]


def main():
    torch.set_num_threads(14)
    fresh = problems("add3", 1000, 3)
    out = {}
    for name, strength, path in CASES:
        tok, model = load()
        if strength:
            damage(model, strength)
        kept = json.load(open(path))["kept"] if path else []
        for k in kept:
            apply(model, k["edit"])
        out[name] = {"accuracy": accuracy(tok, model, fresh)[0], "edits": len(kept)}
        print(name, out[name], flush=True)
        del model
    json.dump({"problems": len(fresh), "seed": 3, "results": out}, open("confirm.json", "w"), indent=1)


if __name__ == "__main__":
    main()
