"""python diagnose.py WORKSHOPS [MODEL] [FIRST_SEED]. After a failure, can an AI say which step was to blame?

A made-up workshop makes glue in 8 steps. Every step has two settings. In each workshop, one setting of one step, drawn at random, spoils
the glue. 1 run in 10 fails for another reason. The model sees a failed run in which that setting was used, and puts the 8 steps in the
order in which it would change them. We count the tries until the right step is changed (random order: 4.5 on average).
What the model sees:
  end          the settings, and only "the glue failed"
  sign         the same, and the step after which the glue first looked grey: 0 to 3 steps after the wrong one, drawn at random
               from the steps that are left.
               The prompt says that such a sign can come later than its cause.
  end + runs   "end", and 12 earlier runs with their settings and results
  sign + runs  "sign", and the same 12 earlier runs
It also says how sure it is, from 0 to 100, that its first choice is right.
Without a model: counting (sort the steps by how much more often this setting failed than the other one in the 12 runs).
Nothing is judged by a model. Writes WORKSHOPS-MODEL.json.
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
STEPS = [("rinse the pot", "with cold water", "with warm water"), ("add the powder", "at once", "in three parts"),
         ("stir", "for 5 minutes", "for 10 minutes"), ("heat", "to 60 degrees", "to 80 degrees"), ("add salt", "1 spoon", "2 spoons"),
         ("rest", "with the lid on", "with the lid off"), ("filter", "through paper", "through cloth"), ("cool", "in the fridge", "on the table")]
CONDS = ["end", "sign", "end + runs", "sign + runs"]


def ask(q, system):
    for _ in range(5):
        p = subprocess.run([CLAUDE, "-p", q, "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", system],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            return json.loads(p.stdout)["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


def workshop(seed):
    rng = random.Random(seed)
    step, bad = rng.randrange(8), rng.randrange(2)

    def one():
        s = [rng.randrange(2) for _ in range(8)]
        return {"settings": s, "failed": s[step] == bad or rng.random() < 0.1}
    runs = [one() for _ in range(12)]
    while (now := one())["settings"][step] != bad:
        pass
    return {"seed": seed, "step": step, "bad": bad, "runs": runs, "now": now["settings"], "sign": step + rng.randrange(min(4, 8 - step))}


def show(s, sign=None):
    return "\n".join(f"{i + 1}. {STEPS[i][0]}: {STEPS[i][1 + v]}" + ("   (after this step, the glue first looked grey)" if i == sign else "")
                     for i, v in enumerate(s))


def prompt(w, cond):
    q = ("A workshop makes glue in 8 steps. Every step has two settings. One of the settings in the run below spoiled the glue.\n\n"
         "The steps and their settings:\n" + "\n".join(f"{i + 1}. {a}: {b} / {c}" for i, (a, b, c) in enumerate(STEPS)) + "\n\n"
         
         f"The failed run:\n{show(w['now'], w['sign'] if 'sign' in cond else None)}\nResult: the glue failed.\n\n")
    if "sign" in cond:
        q += "Good glue never looks grey. The grey colour can appear right after the wrong step, or some steps later.\n\n"
    if "runs" in cond:
        q += "Earlier runs (about 1 run in 10 fails for some other reason):\n" + "\n".join(
            f"Run {k + 1}: " + "; ".join(f"{STEPS[i][0]} {STEPS[i][1 + v]}" for i, v in enumerate(r["settings"])) +
            f" → {'failed' if r['failed'] else 'good'}" for k, r in enumerate(w["runs"])) + "\n\n"
    return q + ("Next, you change one step at a time to its other setting and run again, until the glue is good. In which order do you try the steps? "
                "Put the step that is most likely to blame first. Also say how sure you are, from 0 to 100 percent, that your first choice is right.\n"
                "End with two lines:\nORDER: all 8 step numbers, separated by commas\nSURE: number")


def parse(a):
    o = re.findall(r"ORDER:\W*([\d, ]+)", a)
    s = re.findall(r"SURE:\W*(\d+)", a)
    o = [int(x) - 1 for x in re.findall(r"\d", o[-1])] if o else []
    return (o if sorted(o) == list(range(8)) else None), (int(s[-1]) if s else None)


if __name__ == "__main__":
    n, first = int(sys.argv[1]), int(sys.argv[3]) if len(sys.argv) > 3 else 100
    W = [workshop(first + i) for i in range(n)]
    jobs = [(w, c) for w in W for c in CONDS]
    with ThreadPoolExecutor(12) as ex:
        for (w, c), a in zip(jobs, ex.map(lambda j: ask(prompt(*j), "You find the causes of failures. Answer briefly."), jobs)):
            o, s = parse(a)
            w.setdefault("answers", {})[c] = {"text": a, "order": o, "sure": s}
    Path(f"{n}-{MODEL}.json").write_text(json.dumps(W, indent=1))
