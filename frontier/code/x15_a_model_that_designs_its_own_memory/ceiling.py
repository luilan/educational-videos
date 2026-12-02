"""Which test questions can no memory answer? A rule asked for the first time, and the first question after each rule
changed (its new number has not been seen yet). Replays the best design's memory (no model) on the test stream and
lists the adaptation questions where it does not recall the current rule; also keeps one two-step recall as an
example. → ceiling.json"""
import json
import re

import alma
from memory_bench import UNITS, stream

tasks, w = stream()
g = alma.Guarded(open("runs/design_2.py").read())
missed, example = [], None
for x in tasks:
    lines = g.recall(x)
    if example is None and x["kind"] == "transfer" and x["t"] >= 150:
        example = {"t": x["t"], "question": x["question"], "answer": x["answer"], "recalled": lines}
    if x["kind"] == "adaptation":
        i = x["rules"][0]
        if not any(f"1 {UNITS[i]} = {w['new_rates'][i]} {UNITS[i + 1]}" in l for l in lines):
            missed.append({"t": x["t"], "question": x["question"], "recalled": lines[:2]})
    g.store(x)
first = sum(x["kind"] == "first" for x in tasks)
out = {"first_time_questions": first, "adaptation_missed_by_memory": missed, "transfer_example": example,
       "ceiling": (len(tasks) - first - len(missed)) / len(tasks)}
print(json.dumps(out, indent=1))
json.dump(out, open("ceiling.json", "w"), indent=1)
