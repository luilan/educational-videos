"""Count everything: python score.py. Writes scores.json (used by the episode) and prints the table."""
import json


def load(n):
    return json.load(open(n))["replies"]


def count(rows):
    out = {"right": sum(r["right"] for r in rows), "of": len(rows)}
    if "out_tokens" in rows[0]:
        out["tokens_written"] = round(sum(r["out_tokens"] for r in rows) / len(rows))
    return out


S = {}
for name in ("haiku", "haiku_tool", "sonnet"):
    rows = load(name + ".json")
    S[name] = {"all": count(rows), **{f"{k} {s}": count([r for r in rows if (r["kind"], r["size"]) == (k, s)])
                                      for k, s in dict.fromkeys((r["kind"], r["size"]) for r in rows)}}
rows = load("long.json")
S["long"] = {f"{d} digits, {'calculator' if t else 'no tool'}": count([r for r in rows if (r["size"], r["tool"]) == (d, t)]) for d in (15, 20) for t in (False, True)}
rows = load("small.json")
S["small"] = {f"{m} {d}": count([r for r in rows if (r["mode"], r["size"]) == (m, d)]) for m, d in dict.fromkeys((r["mode"], r["size"]) for r in rows)}
json.dump(S, open("scores.json", "w"), indent=1)
for k, v in S.items():
    for g, c in v.items():
        print(f"{k:11} {g:26} {c['right']:3}/{c['of']:<3} {c.get('tokens_written', '')}")
