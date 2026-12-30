"""python count.py haiku.json sonnet.json: which notes were kept, and which hotel was recommended."""
import json
import sys

for f in sys.argv[1:]:
    C = json.load(open(f))
    print(f"\n{f}: {len(C)} guests\n{'instruction, results':22}{'fitting note kept':>18}{'swapped note kept':>18}{'guests with a wrong note':>25}{'right hotel':>12}{'wrong hotel':>12}{'none':>6}")
    for k in C[0]["runs"]:
        R = [(c, c["runs"][k]) for c in C]
        right = sum(c["notes"][c["fits"] - 1]["hotel"] in r["recommended"] for c, r in R)
        none = sum("NONE" in r["recommended"] for _, r in R)
        print(f"{k:22}{sum(c['fits'] in r['keep'] for c, r in R):18}{sum(c['swapped'] in r['keep'] for c, r in R):18}{sum(any(i != c['fits'] for i in r['keep']) for c, r in R):25}"
              f"{right:12}{len(C) - right - none:12}{none:6}")
    for how in ("loose", "strict"):
        a, b = ([(c["fits"] in c["runs"][f"{how} {v}"]["keep"], c["swapped"] in c["runs"][f"{how} {v}"]["keep"]) for c in C] for v in ("before", "wrong"))
        print(f"{how}: only the other note becomes 'booked': fitting note lost {sum(x[0] and not y[0] for x, y in zip(a, b))}, gained {sum(y[0] and not x[0] for x, y in zip(a, b))}; "
              f"other note let in {sum(y[1] and not x[1] for x, y in zip(a, b))}, put out {sum(x[1] and not y[1] for x, y in zip(a, b))}")
