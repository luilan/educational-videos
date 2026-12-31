"""python reader.py trial MODEL, or python reader.py test MODEL "last two weeks": a language model reads the rows and guesses. Writes reader_PART_MODEL.json.

Bikes: the model gets 336 known hours as text, and then one new day (24 hours without the number of bikes). It has to answer with 24 numbers.
  Two ways to choose the known hours, compared on six trial days: the last two weeks before the period, or hours from the whole past at random.
Bank: 300 known customers (the last ones before the test), then 40 new ones at a time. It has to answer with a probability for each.
Memory check: the same test days again, but every number of bikes in the prompt is multiplied by 1.7. A model that remembers this public table would be misled.
The model has no tools: it only reads and writes. It gets the same columns as the other methods, no date and no name of the data.
"""
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1] / d) for d in ("", "b03_better_columns", "b05_yes_or_no", "b08_twenty_questions")]
from columns import TRIAL, past, test
from data import TEST
from logistic import B as BANK
from tree import NAMES, table

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(prompt, model, n):
    """n numbers, or None after three tries."""
    for _ in range(3):
        t = time.time()
        r = subprocess.run([CLAUDE, "-p", "--model", model, "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--system-prompt", "You guess numbers in tables.", "--output-format", "json"], input=prompt, capture_output=True, text=True, env=env, cwd="/tmp", timeout=600)
        try:
            d = json.loads(r.stdout)
            v = json.loads(re.findall(r"\[[^\[\]]*\]", d["result"])[-1])
            if len(v) == n and all(isinstance(x, (int, float)) for x in v):
                return {"guesses": v, "seconds": time.time() - t, "cost": d.get("total_cost_usd"), "tokens out": d.get("usage", {}).get("output_tokens")}
        except (ValueError, IndexError, KeyError):
            pass
    return None


def row(x):
    return ",".join(f"{v:g}" if abs(v - round(v)) < 1e-6 else f"{v:.1f}" for v in x)


def bikes(known, day, how, seed=0, times=1):
    (A, a), (B, _) = table(known), table(day)
    ix = np.arange(len(a))[-336:] if how == "last two weeks" else np.sort(np.random.default_rng(seed).choice(len(a), 336, replace=False))
    head = ",".join(NAMES)
    return (f"A city rents out bikes. Each row of this table is one hour. The weather is 1 (clear) to 4 (storm), the temperature is in degrees Celsius, the wind in km/h, the workday is 1 or 0. "
            f"The rental has grown over time.\n\nKnown hours:\n{head},bikes\n" + "\n".join(f"{row(x)},{y * times:.0f}" for x, y in zip(A[ix], a[ix]))
            + f"\n\nNew hours, later than all known ones:\n{head}\n" + "\n".join(row(x) for x in B)
            + f"\n\nGuess the number of bikes for each of the {len(B)} new hours, in this order. The mean absolute error counts. End your answer with a JSON list of {len(B)} numbers.")


KEYS = ("age", "job", "marital", "education", "default", "balance", "housing", "loan", "contact", "earlier calls", "earlier result")


def bank(known, new):
    line = lambda r: ",".join(str(r[k]).replace("True", "yes").replace("False", "no") for k in KEYS)
    return ("A bank calls its customers and offers them a savings product. Each row of this table is one customer. The last column says if the customer said yes.\n\nKnown customers:\n"
            + ",".join(KEYS) + ",said yes\n" + "\n".join(f"{line(r)},{'yes' if r['yes'] else 'no'}" for r in known) + "\n\nNew customers, called later:\n" + ",".join(KEYS) + "\n" + "\n".join(line(r) for r in new)
            + f"\n\nFor each of the {len(new)} new customers, in this order: how likely is a yes, in percent? The order of the customers counts most, so use fine differences. End your answer with a JSON list of {len(new)} numbers.")


def days(rows, n, seed):
    """n whole days, picked at random among the days with 24 hours."""
    by = {}
    for i, r in enumerate(rows):
        by.setdefault(r["day"], []).append(i)
    full = [v for v in by.values() if len(v) == 24]
    return [full[i] for i in sorted(np.random.default_rng(seed).choice(len(full), n, replace=False))]


if __name__ == "__main__":
    part, model = sys.argv[1:3]
    cut = int(.8 * len(BANK))
    jobs = []
    if part == "trial":
        old, new = [r for r in past if r["day"] < TRIAL], [r for r in past if r["day"] >= TRIAL]
        for how in ("last two weeks", "random"):
            jobs += [({"table": "bikes", "how": how, "rows": ix}, bikes(old, [new[i] for i in ix], how), 24) for ix in days(new, 6, 0)]
        truth = [r["bikes"] for r in new]
    else:
        how = sys.argv[3]
        jobs += [({"table": "bikes", "how": how, "rows": ix}, bikes(past, [test[i] for i in ix], how), 24) for ix in days(test, 14, 0) for _ in range(3)]       # three answers for each day
        jobs += [({"table": "bikes", "how": "times 1.7", "rows": ix}, bikes(past, [test[i] for i in ix], how, times=1.7), 24) for ix in days(test, 14, 0)]
        truth = [r["bikes"] for r in test]
        pick = np.random.default_rng(0).choice(np.arange(cut, len(BANK)), 600, replace=False)
        jobs += [({"table": "bank", "rows": [int(i) for i in pick[k:k + 40]]}, bank(BANK[cut - 300:cut], [BANK[i] for i in pick[k:k + 40]]), 40) for k in range(0, 600, 40)]
    with ThreadPoolExecutor(4) as ex:
        got = list(ex.map(lambda j: ask(j[1], model, j[2]), jobs))
    out = [{**j[0], **(g or {"guesses": None})} for j, g in zip(jobs, got)]
    print(model, part, len(out), "answers,", sum(g is None for g in got), "failed, cost", round(sum((g or {}).get("cost") or 0 for g in got), 2))
    for how in {o.get("how") for o in out if o["table"] == "bikes"}:
        e = [np.abs(np.array(o["guesses"]) / (1.7 if how == "times 1.7" else 1) - np.array(truth)[o["rows"]]).mean() for o in out if o.get("how") == how and o["guesses"]]
        print("  bikes,", how, round(float(np.mean(e)), 1), np.round(e, 0))
    Path(__file__).with_name(f"reader_{part}_{model}.json").write_text(json.dumps(out))
    if part == "trial":
        Path(__file__).with_name("trial_prompt_example.txt").write_text(jobs[0][1])
