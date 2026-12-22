"""Give Claude a guest list and a list of steps to follow, then check the list after every step.

    python ask_claude.py haiku 10    # 30 new chats, 10 steps each: writes haiku_10.json
    python ask_claude.py haiku 40
    python ask_claude.py haiku 120

Every chat gets its own random list and steps. The right answer is worked out by this script, so checking needs no judgement.
"""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

NAMES = ("Ana Ben Carla David Elena Frank Grace Hugo Irene Jack Karen Leo Maria Nina Oscar Paula Quentin Rosa Samuel Teresa "
         "Victor Wendy Xavier Yolanda Zoe Adam Bella Chris Diana Ethan Fiona George Hannah Ivan Julia Kevin Laura Martin "
         "Nora Oliver Peter Rachel Simon Tina").split()
PLACE = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
N = 30
CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def make(seed, steps):
    r = random.Random(seed)
    names = r.sample(NAMES, 10)
    start, spare = list(names), [n for n in NAMES if n not in names]
    texts, states, last = [], [], None
    for _ in range(steps):
        kinds = ["swap", "move", "reverse", "length", "alpha", "replace", "tofront"]
        kind = r.choice([k for k in kinds if k != last])
        last = kind
        if kind == "swap":
            i, j = sorted(r.sample(range(10), 2))
            names[i], names[j] = names[j], names[i]
            text = f"Swap the {PLACE[i]} and {PLACE[j]} names."
        elif kind == "move":
            n = r.choice(names)
            j = r.choice([k for k in range(10) if k != names.index(n)])
            names.remove(n)
            names.insert(j, n)
            text = f"Move {n} to {PLACE[j]} place."
        elif kind == "reverse":
            names.reverse()
            text = "Reverse the whole list."
        elif kind == "length":
            names.sort(key=len)
            text = "Sort by the length of the name, shortest first. Names of the same length keep their order."
        elif kind == "alpha":
            names[5:] = sorted(names[5:])
            text = "Put the last five names in alphabetical order. Leave the first five as they are."
        elif kind == "replace":
            i, new = r.randrange(10), spare.pop(r.randrange(len(spare)))
            spare.append(names[i])
            names[i] = new
            text = f"Replace the {PLACE[i]} name with {new}."
        else:
            names[:] = names[-3:] + names[:-3]
            text = "Move the last three names to the front, in the same order."
        texts.append(text)
        states.append(list(names))
    ask = ("Here is my guest list:\n" + ", ".join(start) + "\n\nFollow these steps in order. After each step, write the step "
           "number and the full list.\n\n" + "\n".join(f"{i}. {t}" for i, t in enumerate(texts, 1)))
    return ask, states


def call(q, model):
    for _ in range(4):
        with tempfile.TemporaryDirectory() as d:
            p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                                "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                               capture_output=True, text=True, timeout=900, env=env, cwd=d)
        if p.returncode == 0:
            return json.loads(p.stdout)
        time.sleep(8)
    raise RuntimeError("claude failed")


def lists(answer):
    """{step number: names}. If a step is written twice (the model corrected itself), the last one counts."""
    out, step = {}, None
    for line in answer.split("\n"):
        m = re.match(r"[^A-Za-z0-9]*(?:Step )?(\d+)\b", line)
        if m:
            step = int(m.group(1))
        found = [w for w in re.findall(r"[A-Z][a-z]+", line) if w in NAMES]
        if step and len(found) >= 8 and "inal" not in line:
            out[step] = found
    return out


def chat(seed, model, steps):
    ask, states = make(seed, steps)
    a = call(ask, model)
    got = lists(a["result"])
    ok = [got.get(i) == s for i, s in enumerate(states, 1)]
    return {"chat": seed, "ask": ask, "right": states, "answer": a["result"], "step_ok": ok, "missing": [i for i in range(1, steps + 1) if i not in got],
            "models": sorted(a.get("modelUsage", {}))}


if __name__ == "__main__":
    model, steps = sys.argv[1], int(sys.argv[2])
    n = int(sys.argv[3]) if len(sys.argv) > 3 else N
    with ThreadPoolExecutor(6) as ex:
        rows = list(ex.map(lambda s: chat(s, model, steps), range(1, n + 1)))
    json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "steps": steps, "chats": rows},
              open(f"{model}_{steps}.json", "w"), indent=1, ensure_ascii=False)
    for r in rows:
        bad = [i for i, x in enumerate(r["step_ok"], 1) if not x]
        print(r["chat"], "all right" if not bad else f"{len(bad)} wrong, first at {bad[0]}, end {'right' if r['step_ok'][-1] else 'wrong'}",
              "missing " + str(r["missing"]) if r["missing"] else "")
