"""Episode 7 of The Frontier: does the model understand its edits?

Takes episode 5's six kept edits (Qwen3.5-0.8B, diagnose + probe + self-edit) apart, on the same 1,000 fresh
problems as episode 5's confirm.py (seed 3):

  alone        each edit applied by itself to the original model
  leave-out    the final model with one edit removed (the others kept, in order)
  ask          before any measurement, the original model is shown each edit and asked whether it will make it
               better or worse at adding numbers, and why (greedy, one sentence)

Writes ablate.json. About 2.5 hours on a CPU:  python ablate.py
"""
import json
import re

import torch

from qwen_arith import accuracy, generate, load, problems

KEPT = json.load(open("../x05_diagnosing_its_own_mistakes/run_diagnose.json"))["kept"]

ASK = """You are Qwen3.5-0.8B. Each of your RMSNorm layers multiplies its channels by (1 + w). Someone made this edit to
your own weights: {edit}
Will this edit make you better or worse at adding three 3-digit numbers? Answer "better" or "worse" first, then give
one short reason."""


@torch.no_grad()
def apply_all(model, edits):
    sd = dict(model.named_parameters())
    saved = {}
    for e in edits:
        w = sd[e["tensor"]]
        saved.setdefault(e["tensor"], w.clone())
        if e["op"] == "scale":
            w.mul_(e["factor"])
        elif e["op"] == "fill":
            w.fill_(e["value"])
        else:
            w[e["index"]] = e["value"]

    def undo():
        for n, v in saved.items():
            sd[n].copy_(v)
    return undo


def main():
    torch.set_num_threads(10)
    tok, model = load()
    fresh = problems("add3", 1000, 3)
    edits = [k["edit"] for k in KEPT]
    out = {"edits": KEPT, "ask": [], "alone": [], "leave_out": []}
    for e in edits:                                   # ask first, on the unedited model
        r = generate(tok, model, [ASK.format(edit=json.dumps(e))], max_new_tokens=60, batch=1)[0].strip()
        m = re.match(r"\W*(better|worse)", r, re.I)
        out["ask"].append({"edit": e, "reply": r, "says": m.group(1).lower() if m else None})
        print("ask", e, "->", r[:120], flush=True)
    base = accuracy(tok, model, fresh)[0]
    undo = apply_all(model, edits)
    final = accuracy(tok, model, fresh)[0]
    undo()
    out["original"], out["final"] = base, final
    print("original", base, "final", final, flush=True)
    for i, e in enumerate(edits):
        undo = apply_all(model, [e])
        a = accuracy(tok, model, fresh)[0]
        undo()
        undo = apply_all(model, edits[:i] + edits[i + 1:])
        l = accuracy(tok, model, fresh)[0]
        undo()
        out["alone"].append({"edit": e, "accuracy": a, "gain_vs_original": a - base})
        out["leave_out"].append({"edit": e, "accuracy": l, "loss_vs_final": final - l})
        print(i, e, "alone", a, "leave-out", l, flush=True)
        json.dump(out, open("ablate.json", "w"), indent=1)
    json.dump(out, open("ablate.json", "w"), indent=1)


if __name__ == "__main__":
    main()
