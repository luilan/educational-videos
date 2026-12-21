"""Re-score the saved replies: python score.py. Reads small.json and claude.json, writes scores.json.

Taking the last number in a reply is wrong here: a reply that ends with "the 4 smaller candles don't change the answer"
would count as 4. (That mistake first gave Claude 31 of 40 on the "extra" version; all nine were right answers.) So the
stated answer is used, in this order: "Answer: N", a boxed number, the last bold number, else the last number that is
not the irrelevant detail's.
"""
import json
import re

from problems import VERSIONS

N = r"(\d[\d,]*)"


def stated(r):
    for pat in (r"(?:Answer|Respuesta)\W*" + N, r"boxed\{\D*?" + N, r"\*\*[^*\n]*?" + N + r"[^*\n\d]*\*\*", N):
        m = re.findall(pat, r)
        if m:
            return int(m[-1].replace(",", ""))


if __name__ == "__main__":
    out = {}
    for f in ("small", "claude"):
        try:
            d = json.load(open(f + ".json"))
        except FileNotFoundError:
            continue
        out[f] = {}
        for v in VERSIONS:
            g = [stated(r["reply"]) for r in d[v]]
            ok = [a == r["truth"] for a, r in zip(g, d[v])]
            out[f][v] = {"right": sum(ok), "of": len(ok), "ok": ok}
            print(f, v, sum(ok), "/", len(ok))
        base = out[f]["original"]["ok"]
        for v in VERSIONS[1:]:
            o = out[f][v]
            o["lost"], o["gained"] = sum(a and not b for a, b in zip(base, o["ok"])), sum(b and not a for a, b in zip(base, o["ok"]))
            print("  vs original,", v, "lost", o["lost"], "gained", o["gained"])
    json.dump(out, open("scores.json", "w"), indent=1)
