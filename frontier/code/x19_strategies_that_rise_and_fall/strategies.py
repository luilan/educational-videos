"""Strategies that rise and fall: which answer styles our episode-17 self-training kept, and how accurate each was.

    python strategies.py     # reads ../x17_does_self_improvement_compound/samples_round*.jsonl, writes results.json (seconds)

The samples of round r were written by the model of round r-1 (round 1 = the base model), 4 per training problem at
temperature 0.8. Styles (not exclusive):
  compact: under 60 characters, like the worked example in the prompt ("4 * 6 = 24, 30 + 24 = 54 / Answer: 54")
  latex:   uses LaTeX math markup (\\[ ... \\], \\( ... \\) or \\text)
  steps:   announces steps ("Step 1", "First,")
  bold:    uses **bold** markdown
For compact vs long answers we also compare accuracy within the same problems (problems that got both styles in that
round), which removes the effect of some problems being easier.
"""
import json
import re
from collections import defaultdict
from pathlib import Path

SRC = Path(__file__).parent.parent / "x17_does_self_improvement_compound"
STYLES = {"compact": lambda o: len(o) < 60,
          "latex": lambda o: bool(re.search(r"\\\[|\\\(|\\text", o)),
          "steps": lambda o: bool(re.search(r"(?i)step \d|first,", o)),
          "bold": lambda o: "**" in o}
res = {"rounds": []}
for r in (1, 2, 3):
    L = [json.loads(l) for l in (SRC / f"samples_round{r}.jsonl").read_text().splitlines()]
    row = {"round": r, "samples": len(L), "correct": sum(x["correct"] for x in L) / len(L),
           "mean_chars": sum(len(x["out"]) for x in L) / len(L), "styles": {}}
    for name, f in STYLES.items():
        S = [x for x in L if f(x["out"])]
        row["styles"][name] = {"share": len(S) / len(L), "acc": sum(x["correct"] for x in S) / max(1, len(S))}
    by = defaultdict(lambda: {"c": [], "l": []})
    for x in L:
        by[x["problem"]]["c" if len(x["out"]) < 60 else "l"].append(x["correct"])
    both = [v for v in by.values() if v["c"] and v["l"]]
    row["paired"] = {"problems": len(both),
                     "compact_acc": sum(sum(v["c"]) / len(v["c"]) for v in both) / max(1, len(both)),
                     "long_acc": sum(sum(v["l"]) / len(v["l"]) for v in both) / max(1, len(both))}
    res["rounds"].append(row)
    st = row["styles"]
    print(f"round {r} (samples by the round-{r - 1} model): correct {row['correct'] * 100:.1f}%, mean {row['mean_chars']:.0f} chars; "
          f"compact {st['compact']['share'] * 100:.1f}%, latex {st['latex']['share'] * 100:.1f}%, steps {st['steps']['share'] * 100:.1f}%, "
          f"bold {st['bold']['share'] * 100:.1f}%; same problems ({row['paired']['problems']}): compact {row['paired']['compact_acc'] * 100:.1f}% "
          f"vs long {row['paired']['long_acc'] * 100:.1f}%")
json.dump(res, open("results.json", "w"), indent=1)
