"""python lessons.py SHOPS [MODEL]. Should an agent trust a lesson from one case, or test it first?

A repair shop gets made-up machines with five signs (lamp, sound, smell, room, age), and one of three parts is broken. In every shop one
sign, drawn at random, really tells you the part, but only in 85% of the cases. The other four signs mean nothing.
  1. learn: 15 lessons, one for each sign value, each taken from ONE finished case: "If the lamp is red, replace the velk."
            (We build them, so that the lessons cover all signs. When Claude Haiku 5.5 chose the sign, it nearly always chose the smell.)
  2. test:  48 other finished cases. The agent repairs 8 of them where the sign is present, with only this lesson in its notes.
            A lesson passes if at least 6 of the 8 repairs were right (guessing: 1 in 3). Quick test: the first 2, both right.
  3. use:   20 new machines, answered with
            none      no notes
            all       all 15 lessons
            tested 2  the lessons that passed the quick test
            tested 8  the lessons that passed the test with 8
            random 8  equally many lessons as "tested 8", drawn at random
            cases     no lessons: the 48 finished test cases themselves
Nothing is judged by a model. Writes SHOPS-MODEL.json.
"""
import json
import os
import random
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
MODEL = sys.argv[2] if len(sys.argv) > 2 else "claude-haiku-5-5"
SIGNS = {"lamp": ["red", "green", "white"], "sound": ["buzzing", "clicking", "silent"], "smell": ["sweet", "smoky", "none"],
         "room": ["kitchen", "office", "garage"], "age": ["new", "five years", "ten years"]}
PARTS = ["dorn", "velk", "mip"]
P = 0.85


def ask(q, system):
    for _ in range(5):
        p = subprocess.run([CLAUDE, "-p", q, "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", system],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            return json.loads(p.stdout)["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


def show(m):
    return ", ".join(f"{k}: {m[k]}" for k in SIGNS)


def repair(m, notes):
    head = f"Your notes:\n{notes}\n\n" if notes else ""
    a = ask(f"{head}A machine is broken. Signs: {show(m)}.\nWhich part must be replaced: {', '.join(PARTS)}? Choose the most likely one. "
            "End with one line: PART: name", "You repair machines. Exactly one part is broken in each machine. Answer briefly.")
    x = re.findall(r"PART:\W*(\w+)", a)
    return x[-1].lower() if x else ""


def shop(seed):
    rng = random.Random(seed)
    true = rng.choice(list(SIGNS))
    parts = PARTS[:]; rng.shuffle(parts)
    rule = dict(zip(SIGNS[true], parts))

    def machine():
        m = {k: rng.choice(v) for k, v in SIGNS.items()}
        good = rule[m[true]]
        m["part"] = good if rng.random() < P else rng.choice([p for p in PARTS if p != good])
        return m
    lessons = []
    for sign, values in SIGNS.items():
        for v in values:
            while (m := machine())[sign] != v:
                pass
            lessons.append({"sign": sign, "value": v, "part": m["part"], "source": m})
    rng.shuffle(lessons)
    return true, rule, lessons, [machine() for _ in range(48)], [machine() for _ in range(20)], rng


def text(l):
    return f"If {l['sign']} is {l['value']}, replace the {l['part']}."


def run(n):
    shops = [shop(100 + s) for s in range(n)]
    with ThreadPoolExecutor(12) as ex:
        base = list(ex.map(lambda a: repair(shops[a[0]][3][a[1]], ""), [(s, i) for s in range(n) for i in range(48)]))
        out, tests = [], []
        for s in range(n):
            L = shops[s][2]
            for i, l in enumerate(L):
                l["cases"] = [j for j, m in enumerate(shops[s][3]) if m[l["sign"]] == l["value"]][:8]
                tests += [(s, i, j) for j in l["cases"]]
            out.append({"seed": s, "true": shops[s][0], "rule": shops[s][1], "pool": shops[s][3], "fresh": shops[s][4],
                        "base": base[48 * s:48 * s + 48], "lessons": L})
        ans = dict(zip(tests, ex.map(lambda a: repair(shops[a[0]][3][a[2]], "- " + text(out[a[0]]["lessons"][a[1]])), tests)))
        for s, o in enumerate(out):
            for i, l in enumerate(o["lessons"]):
                l["with"] = [ans[(s, i, j)] for j in l["cases"]]
                l["ok"] = [w == o["pool"][j]["part"] for w, j in zip(l["with"], l["cases"])]
            t8 = [i for i, l in enumerate(o["lessons"]) if sum(l["ok"]) >= 6]
            o["sets"] = {"none": [], "all": list(range(15)), "tested 2": [i for i, l in enumerate(o["lessons"]) if sum(l["ok"][:2]) == 2], "tested 8": t8,
                         "random 8": sorted(shops[s][5].sample(range(15), len(t8)))}
            o["notes"] = {k: "\n".join("- " + text(o["lessons"][i]) for i in v) for k, v in o["sets"].items()}
            o["notes"]["cases"] = "\n".join(f"- {show(m)} → {m['part']}" for m in o["pool"])
        q = [(s, k, i) for s in range(n) for k in out[s]["notes"] for i in range(20)]
        for (s, k, i), a in zip(q, ex.map(lambda a: repair(out[a[0]]["fresh"][a[2]], out[a[0]]["notes"][a[1]]), q)):
            out[s].setdefault("answers", {}).setdefault(k, []).append(a)
    return out


if __name__ == "__main__":
    Path(f"{sys.argv[1]}-{MODEL}.json").write_text(json.dumps(run(int(sys.argv[1])), indent=1))
