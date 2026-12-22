"""python count.py. Counts how many clocks each model read correctly. One minute too early or too late still counts as correct."""
import glob
import json
import re
from pathlib import Path

rows = json.loads((Path(__file__).parent / "clocks.json").read_text())


def minutes(text):
    m = re.search(r"(\d{1,2}):(\d{2})", text)
    return (int(m[1]) % 12) * 60 + int(m[2]) if m else None


def error(answer, true):
    a, t = minutes(answer), minutes(true)
    return 720 if a is None else min((a - t) % 720, (t - a) % 720)


if __name__ == "__main__":
    for f in sorted(glob.glob("claude-*.json")):
        r = json.load(open(f))
        e = [error(a, row["time"]) for a, row in zip(r["answers"], rows)]
        num = sum(x <= 1 for x, row in zip(e, rows) if row["numbers"])
        print(r["model"], r["date"], "correct", sum(x <= 1 for x in e), "of", len(e), "| with numbers", num, "of 50 | exact", sum(x == 0 for x in e),
              "| within 5 min", sum(x <= 5 for x in e), "| median error", sorted(e)[50], "min")
