"""python count.py FILE. Counts; writes counts.txt and results.json."""
import json
import sys
from collections import Counter

D = json.load(open(sys.argv[1]))
L = [(o, l) for o in D for l in o["lessons"]]
real = lambda o, l: l["sign"] == o["true"] and o["rule"][l["value"]] == l["part"]
out, res = [], {"lessons": len(L), "real": sum(real(*x) for x in L), "tests": {}, "fresh": {}}
out.append(f"{len(D)} shops, {len(L)} lessons from one case each; {res['real']} state the real rule")
out.append("signs that matter: " + str(dict(Counter(o["true"] for o in D))) + f"; fewest tests for a lesson: {min(len(l['ok']) for _, l in L)}")
b = [(a == m["part"]) for o in D for a, m in zip(o["base"], o["pool"])]
out.append(f"test cases without a lesson: right {sum(b)}/{len(b)}")
for name, f in (("real", True), ("useless", False)):
    t = [x for o, l in L if real(o, l) == f for x in l["ok"]]
    out.append(f"test cases with a {name} lesson: right {sum(t)}/{len(t)}; answer follows the lesson in "
               f"{sum(w == l['part'] for o, l in L if real(o, l) == f for w in l['with'])}")
for k in ("tested 2", "tested 8"):
    s = [(o, o["lessons"][i]) for o in D for i in o["sets"][k]]
    r = res["tests"][k] = {"passed": len(s), "real": sum(real(*x) for x in s)}
    out.append(f"{k}: {r['passed']} lessons pass, {r['real']} of them real")
for k in D[0]["answers"]:
    ok = [sum(a == m["part"] for a, m in zip(o["answers"][k], o["fresh"])) for o in D]
    r = res["fresh"][k] = {"right": sum(ok), "of": 20 * len(D), "per_shop": ok, "empty": sum(a == "" for o in D for a in o["answers"][k])}
    out.append(f"{k:9} right {r['right']}/{r['of']} ({100 * r['right'] / r['of']:.0f}%)  per shop {ok}  no answer {r['empty']}")
rule = sum(o["rule"][m[o["true"]]] == m["part"] for o in D for m in o["fresh"])
res["best"] = rule
out.append(f"knowing the real rule: {rule}/{20 * len(D)}")
open("counts.txt", "w").write("\n".join(out) + "\n")
json.dump(res, open("results.json", "w"), indent=1)
print("\n".join(out))
