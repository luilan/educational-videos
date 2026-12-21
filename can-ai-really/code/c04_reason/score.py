"""Counts right answers: python score.py. Writes scores.json.

Every reply was read by hand. All the definite mistakes were the famous puzzle's answer given to the changed puzzle, so each is
found by that answer in the reply's first line. Rules for the unclear cases are in the README."""
import json
import re
from collections import Counter

FAMOUS_ANSWER = {"river": r"\b7\b", "bridge": r"\b17\b", "switches": r"^Use the heat trick", "months": r"answer is \*\*12"}
rs = [dict(r, test=r["version"]) for r in json.load(open("claude.json"))["replies"]] + json.load(open("more.json"))["replies"]


def right(r):
    if r["test"] == "famous":
        return True  # by hand: 75 of 75 final answers
    first = r["reply"].split("\n")[0]
    if r["puzzle"] in FAMOUS_ANSWER:
        return not re.search(FAMOUS_ANSWER[r["puzzle"]], first)
    return True  # by hand


out = {}
for t in ("famous", "changed", "warned", "disguised", "bigger"):
    x = [r for r in rs if r["test"] == t]
    bad = Counter(r["puzzle"] for r in x if not right(r))
    out[t] = {"right": sum(map(right, x)), "of": len(x), "wrong": dict(bad), "model": x[0]["models"][0]}
    print(f"{t:10} {out[t]['right']} of {out[t]['of']}  {out[t]['model']}  wrong: {dict(bad)}")
json.dump(out, open("scores.json", "w"), indent=1)
