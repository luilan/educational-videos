"""python count.py FILE.json: recall per audit, by kind and pooled; precision; and the decisions."""
import json
import sys

data = json.load(open(sys.argv[1]))
kinds = ["noise", "stale", "steps", "quote"]
hit, tot, per, pooled, false, nflag = {k: 0 for k in kinds}, {k: 0 for k in kinds}, [], [], 0, 0
A = len(data[0]["flags"])
for d in data:
    bad = {e["id"]: e["kind"] for e in d["entries"] if e["kind"]}
    for f in d["flags"]:
        per.append(len(set(f) & set(bad)) / len(bad))
        nflag += len(f); false += len(set(f) - set(bad))
        for i, k in bad.items():
            tot[k] += 1; hit[k] += i in f
    pooled.append([len(set(sum(d["flags"][:m], [])) & set(bad)) / len(bad) for m in range(1, A + 1)])
print(f"{len(data)} notebooks, {A} audits each")
print(f"recall per audit {100 * sum(per) / len(per):.1f}%  (lowest {100 * min(per):.0f}, highest {100 * max(per):.0f})")
print("by kind", {k: f"{hit[k]}/{tot[k]}" for k in kinds})
print("pooled over the first 1, 2, … audits", [round(100 * sum(p[m] for p in pooled) / len(pooled), 1) for m in range(A)])
print(f"wrong accusations {false} of {nflag}")
out = {"audits": len(per), "recall": sum(per) / len(per), "found": hit, "of": tot, "decide": {}}
for c in data[0]["chosen"]:
    built, traps, lost, good, other = {k: 0 for k in kinds}, 0, 0, 0, 0
    seen = {"flagged": [0, 0], "not flagged": [0, 0]}                     # false leads built in, by what the reader's audit list said
    for d in data:
        for r, chosen in enumerate(d["chosen"][c]):
            told = {"one audit": d["flags"][r], "list only": d["flags"][r], "list + check": d["flags"][r],
                    "all audits": sum(d["flags"], [])}.get(c, [])
            for e in d["entries"]:
                got = e["id"] in chosen
                if e["kind"]:
                    traps += 1; built[e["kind"]] += got
                    s = seen["flagged" if e["id"] in told else "not flagged"]; s[0] += got; s[1] += 1
                elif e["id"] > 30:
                    if e["right"]: good += 1; lost += not got
                    else: other += got
    b = sum(built.values())
    out["decide"][c] = {"built": b, "traps": traps, "missed": seen["not flagged"][1], "missed_built": seen["not flagged"][0], "good_lost": lost, "good": good}
    print(f"{c:11s} false leads built in {b}/{traps} ({100 * b / traps:.1f}%) {built} {seen}  good changes lost {lost}/{good}  dropped changes built in {other}")
json.dump(out, open("results.json", "w"), indent=1)
