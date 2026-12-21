"""Score the saved replies: python score.py. Reads claude.json (and small.json if present), writes scores.json.

years: a reply that starts with a year counts as an answer, right or wrong. Anything else counts as "didn't say" and is
listed in run_scores.txt, so it can be read by a person.
"""
import json
import os
import re

out = {}
for f in ("claude", "small"):
    if not os.path.exists(f + ".json"):
        continue
    d, out[f] = json.load(open(f + ".json")), {}
    for key in ("years", "years_unsure"):
        for level in ("well known", "little known"):
            c = {"right": 0, "wrong": 0, "didnt_say": 0, "off_by": []}
            for r in d[key]:
                if r["level"] != level:
                    continue
                m = re.fullmatch(r"\W*(\d{4})(?:\W.*)?", r["reply"])
                if not m:
                    c["didnt_say"] += 1
                    print(f"[{f} {key}] {r['name']} ({r['year']}): {r['reply'][:230]!r}")
                elif int(m[1]) == r["year"]:
                    c["right"] += 1
                else:
                    c["wrong"] += 1
                    c["off_by"].append(abs(int(m[1]) - r["year"]))
            out[f][f"{key}, {level}"] = c
for f in out:
    for k, c in out[f].items():
        print(f, k, c)
json.dump(out, open("scores.json", "w"), indent=1)
