"""Training a tokenizer, part 3: compare tokenizers at equal training time instead of equal steps.

    python equal_time.py     # reads run_<V>.json, eval.json and episode 3's byte run; writes equal_time.json

For each run we take the validation loss per token logged closest to (at or before) a time budget and convert it to
loss per character with the test set's characters per token (eval.json). Budgets: 750 s (the 1k run's length) and
1,300 s (the 4k run's length). The logged loss uses 64 windows, so these numbers are rougher than eval.json's.
"""
import json
from pathlib import Path

ev = json.load(open("eval.json"))
runs = {"256 (bytes)": json.load(open(Path(__file__).parent.parent / "t03_cleaning" / "run_raw.json"))}
for V in (1024, 4096, 8192, 16384):
    runs[str(V)] = json.load(open(f"run_{V}.json"))
res = {}
for budget in (750, 1300):
    res[str(budget)] = {}
    for k, log in runs.items():
        pts = [c for c in log["curve"] if c["time_s"] <= budget + 1]
        c = pts[-1]
        res[str(budget)][k] = {"step": c["step"], "time_s": c["time_s"], "loss_per_char": c["valid_loss"] / ev[k]["chars_per_token"]}
        print(f"budget {budget:4d} s, {k:12s}: step {c['step']:5d}, loss per char ~{c['valid_loss'] / ev[k]['chars_per_token']:.3f}")
json.dump(res, open("equal_time.json", "w"), indent=1)
