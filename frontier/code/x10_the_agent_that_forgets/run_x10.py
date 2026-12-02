"""Episode 10: the agent that forgets. The whole 240-task stream with the context window as the only memory.

    python run_x10.py      # ~1 h on a shared CPU → results.json
"""
import json
import sys

import torch

from agent import Full, NoMemory, Oracle, Window, load, run
from memory_bench import score, stream


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tasks, w = stream()
    tok, model = load()
    out = {"world": w, "kinds": {k: sum(t["kind"] == k for t in tasks) for k in ("first", "retention", "adaptation", "transfer")}, "runs": {}}
    for name, mem in (("none", NoMemory()), ("window 5", Window(5)), ("window 20", Window(20)),
                      ("full (1,500-token cap)", Full(tok)), ("oracle", Oracle(w))):
        print(name, flush=True)
        c, r, ctx = run(mem, tok, model, tasks)
        out["runs"][name] = {"score": score(tasks, c), "overall": sum(c) / len(c), "mean_context_tokens": sum(ctx) / len(ctx),
                             "max_context_tokens": max(ctx), "correct": c, "replies": r}
        print(name, json.dumps(out["runs"][name]["score"]), round(out["runs"][name]["overall"], 3), flush=True)
        json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
