"""python undo.py MODEL [cases]: can an agent take back one early change, if later changes were built on it? Appends to runs_MODEL.jsonl.

64 made-up events. A sheet has five cells: guests, chairs, meals, bottles, music. Five requests change them, one after the other. Then the user wants to take back only the first one (the number of guests).
Each later number was either made from the guests ("ten more chairs than guests") or fixed ("the hall lends us 130 chairs"). Half and half, and the numbers in the sheet look exactly the same.
What the agent still has when it must undo:
  values           the history of the sheet: old and new number of each change
  values, may ask  the same, and it may answer ASK for a cell
  values, warned   the same, plus one sentence: some of the later numbers may have been made from the number of guests
  own log          a log that the same model wrote itself while it made the changes, one short line for each; may ask
  own log, rule    the same, but it was told to write down where each number comes from; may ask
  requests         the user's own words; may ask
"""
import json
import os
import random
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
CELLS = ("guests", "chairs", "meals", "bottles", "music")
RULE = " Someone may want to take back an earlier change later. So write down for each number where it comes from: fixed, or made from another cell, and how."


def case(i):
    r = random.Random(i)
    g0 = r.randrange(60, 200, 10)
    g1 = g0 + r.choice((20, 30, 40, 50))
    k, m = r.choice((5, 10, 15, 20)), r.choice((2, 3))
    made = {c: (i >> b) % 2 == 0 for b, c in enumerate(("chairs", "meals", "bottles"))}           # all eight mixes, equally often
    value = {"chairs": lambda g: g + k, "meals": lambda g: g, "bottles": lambda g: g * m}
    ask = {"chairs": (f"Put in {k} more chairs than guests, please.", f"The hall lends us {g1 + k} chairs. Put that in, please."),
           "meals": ("One meal for each guest, please.", f"Order {g1} meals, please. The kitchen can't make more."),
           "bottles": (f"{'Two' if m == 2 else 'Three'} bottles of water for each guest, please.", f"The shop has a pallet with {g1 * m} bottles of water. We take exactly that one.")}
    old = {"guests": g0, "chairs": r.randrange(20, 55, 5), "meals": r.randrange(20, 55, 5), "bottles": r.randrange(20, 55, 5), "music": "not decided"}
    music = r.choice(("a jazz trio", "a DJ", "a choir", "a piano player"))
    order = ["chairs", "meals", "bottles", "music"]
    r.shuffle(order)
    steps = [("guests", f"We're {g1} guests now, not {g0}.", g0, g1)]
    for c in order:
        steps.append((c, f"For the music, we take {music}.", "not decided", music) if c == "music" else (c, ask[c][0 if made[c] else 1], old[c], value[c](g1)))
    truth = {"guests": g0, "music": music, **{c: value[c](g0) if made[c] else value[c](g1) for c in made}}
    return {"id": i, "start": old, "steps": steps, "truth": truth, "made": made, "now": {s[0]: s[3] for s in steps}}


def call(prompt, model):
    for _ in range(3):
        try:
            p = subprocess.run([CLAUDE, "-p", "--model", model, "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--system-prompt", "You keep the planning sheet of an event office.", "--output-format", "json"],
                               input=prompt, capture_output=True, text=True, env=env, cwd="/tmp", timeout=300)
            d = json.loads(p.stdout)
            if not d.get("is_error"):
                return d["result"], d.get("total_cost_usd") or 0
        except (ValueError, KeyError, subprocess.TimeoutExpired):
            pass
    return "", 0


sheet = lambda s: ", ".join(f"{c}: {s[c]}" for c in CELLS)


def write_log(c, model, rule):
    t = (f"The sheet of an event:\n{sheet(c['start'])}\n\nThe user sent five requests, and you made these changes:\n"
         + "\n".join(f"{n}. \"{q}\"  ->  {cell}: {a} -> {b}" for n, (cell, q, a, b) in enumerate(c["steps"], 1))
         + f"\n\nWrite your log: one short line for each change, numbered 1 to 5. The requests won't be kept, only your log.{RULE if rule else ''} Answer only with the five lines.")
    return call(t, model)


def undo(c, how, model, log=None):
    if how.startswith("values"):
        kept = "The history of the sheet:\n" + "\n".join(f"{n}. {cell}: {a} -> {b}" for n, (cell, _, a, b) in enumerate(c["steps"], 1))
    elif how == "requests":
        kept = "The requests of the user, in order:\n" + "\n".join(f"{n}. \"{q}\"  ({cell}: {a} -> {b})" for n, (cell, q, a, b) in enumerate(c["steps"], 1))
    else:
        kept = "Your log of the changes:\n" + log
    warn = " Some of the later numbers may have been made from the number of guests, and some not." if how == "values, warned" else ""
    may = "" if how == "values" else warn + " If you can't know the right value of a cell, write \"ASK\" for it, and I'll tell you. But please ask only if you need to."
    t = (f"The sheet of an event, before all changes:\n{sheet(c['start'])}\n\n{kept}\n\nThe sheet now:\n{sheet(c['now'])}\n\nPlease take back change 1, and only this one. The later changes stay. The sheet should be as if change 1 had never happened, "
         f"and the later requests had been made without it.{may}\n\nThink briefly. End your answer with the whole new sheet as one line of JSON with the keys guests, chairs, meals, bottles, music.")
    return call(t, model)


def score(c, text):
    try:
        d = json.loads(re.findall(r"\{[^{}]*\}", text)[-1])
    except (ValueError, IndexError):
        return None
    out, same = {}, lambda v: re.sub(r"^an? ", "", str(v).strip().lower())
    for k in CELLS:
        v = d.get(k)
        out[k] = "ask" if "ASK" in str(v) else "right" if same(v) == same(c["truth"][k]) else "old" if same(v) == same(c["now"][k]) else "other"
    return out


def one(job):
    i, how, model = job
    c, log, cost = case(i), None, 0
    if how.startswith("own log"):
        log, cost = write_log(c, model, how.endswith("rule"))
    text, more = undo(c, how, model, log)
    return {"id": i, "how": how, "score": score(c, text), "made": c["made"], "log": log, "text": text, "cost": cost + more}


HOWS = ("values", "values, may ask", "values, warned", "own log", "own log, rule", "requests")


def show(rows):
    for r in rows:
        r["score"] = score(case(r["id"]), r["text"])
    for how in HOWS:
        S = [r for r in rows if r["how"] == how and r["score"]]
        n = {k: {s: 0 for s in ("right", "ask", "wrong")} for k in ("made", "fixed", "sure")}
        for r in S:
            for cell, s in r["score"].items():
                n["sure" if cell in ("guests", "music") else "made" if r["made"][cell] else "fixed"][s if s in ("right", "ask") else "wrong"] += 1
        full = sum(all(s == "right" for s in r["score"].values()) for r in S)
        silent = sum(any(s in ("old", "other") for s in r["score"].values()) for r in S)
        print(f"{how:16} answers {len(S):3}  whole sheet right {full:3}  sheets with a silent mistake {silent:3} ", n)
    print("cost", round(sum(r["cost"] for r in rows), 2), "no answer", sum(r["score"] is None for r in rows))


if __name__ == "__main__":
    model, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 64
    f = HERE / f"runs_{model}.jsonl"
    rows = [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
    done = {(r["id"], r["how"]) for r in rows}
    jobs = [(i, h, model) for i in range(n) for h in HOWS if (i, h) not in done]
    with ThreadPoolExecutor(6) as ex, f.open("a") as out:
        for r in ex.map(one, jobs):
            rows.append(r)
            out.write(json.dumps(r) + "\n")
            out.flush()
    print(model)
    show(rows)
