"""Count the mistakes.   python count.py haiku_10.json haiku_40.json haiku_120.json sonnet_120.json

"new mistakes" counts steps done wrongly given the list Claude itself had written one step before, so one slip that is carried
along is counted once.
"""
import json
import re
import sys

from ask_claude import PLACE, lists


def apply(names, text):
    n = list(names)
    p = lambda w: PLACE.index(w)
    if m := re.match(r"Swap the (\w+) and (\w+) names", text):
        i, j = p(m[1]), p(m[2])
        n[i], n[j] = n[j], n[i]
    elif m := re.match(r"Move (\w+) to (\w+) place", text):
        if m[1] not in n:
            return None
        n.remove(m[1])
        n.insert(p(m[2]), m[1])
    elif text.startswith("Reverse"):
        n.reverse()
    elif text.startswith("Sort by"):
        n.sort(key=len)
    elif text.startswith("Put the last five"):
        n[5:] = sorted(n[5:])
    elif m := re.match(r"Replace the (\w+) name with (\w+)", text):
        n[p(m[1])] = m[2]
    else:
        n = n[-3:] + n[:-3]
    return n


for f in sys.argv[1:]:
    d = json.load(open(f))
    slips, steps, kinds, missing = 0, 0, {}, 0
    for c in d["chats"]:
        lines = c["ask"].split("\n")
        now = lines[1].split(", ")
        texts = [re.sub(r"^\d+\. ", "", x) for x in lines if re.match(r"\d+\. ", x)]
        got = lists(c["answer"])
        c["slips"] = []
        for i, t in enumerate(texts, 1):
            want = apply(now, t) if len(now) == 10 else None
            steps += 1
            if i not in got:
                missing += 1
                continue
            if got[i] != want:
                slips += 1
                c["slips"].append(i)
                kinds[t.split()[0]] = kinds.get(t.split()[0], 0) + 1
            now = got[i]
    ch = d["chats"]
    print(f"{f}: every step right {sum(all(c['step_ok']) for c in ch)}/{len(ch)}, last list right {sum(c['step_ok'][-1] for c in ch)}/{len(ch)},"
          f" new mistakes {slips} in {steps} steps ({100 - 100 * slips / steps:.2f}% right), missing {missing}, by step {kinds}")
    if "-v" in sys.argv[0:1] or len(sys.argv) == 2:
        for c in ch:
            if c["slips"]:
                print(c["chat"], c["slips"], "| end:", c["answer"].strip().split("\n")[-1][:200])
