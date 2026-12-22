"""python audit.py NOTEBOOKS AUDITS EXPERIMENTS [MODEL]. Can an AI find the false leads in a lab notebook, and does that help it decide?

A made-up notebook: six kinds of data, each with its own baseline, measured three times (so the entry shows how much equal runs
differ). After 18 experiments, every baseline is measured again on cleaned data. All other entries try one change, once, and end with "Adopted" or "Dropped".
After that point we plant 12 false leads, 3 of each kind. In all of them a change is adopted without evidence:
  noise   the gain is smaller than the difference between equal runs of the baseline
  stale   the change is compared with the old baseline, although a newer, better one is already in the notebook
  steps   the run was trained twice as long as the baseline
  quote   the baseline score is quoted wrong
The notebook contains the evidence for each one, but never states a rule. All other entries are right by construction, so scoring
needs no judge: we compare entry numbers.

1. Audit: a fresh model reads the notebook and lists the wrong entries. AUDITS independent runs per notebook.
2. Decide: a fresh model lists the changes tested on the cleaned data that go into the next version, three runs each: alone, told that some conclusions may be wrong ("doubt"), with the
   list of one audit, or with the lists of all audits together.
Writes EXPERIMENTS-MODEL.json.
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
KINDS = ["noise", "stale", "steps", "quote"]
SETTINGS = {"warmup steps": (500, 2000), "weight decay": (0.01, 0.1), "dropout": (0.0, 0.1), "batch size": (32, 64), "layers": (6, 8),
            "attention heads": (8, 12), "label smoothing": (0.0, 0.05), "gradient clipping": (1.0, 0.5), "context length": (256, 512),
            "learning rate": (0.0003, 0.0006), "embedding size": (384, 512), "beta 2": (0.999, 0.95)}
DATA = ["stories", "news", "code", "letters", "recipes", "maths"]


def ask(q, model):
    for _ in range(5):
        p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a careful research assistant."],
                           capture_output=True, text=True, timeout=900, env=env, cwd="/tmp")
        if p.returncode == 0:
            return json.loads(p.stdout)["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


def notebook(seed, n):
    rng = random.Random(seed)
    plan = [("base", d) for d in rng.sample(DATA, 6)]
    combos = rng.sample([(s, d) for s in SETTINGS for d in DATA], n)
    half = 18
    plan += [("try", c) for c in combos[:half]] + [("again", d) for d in rng.sample(DATA, 6)] + [("try", c) for c in combos[half:]]
    wrong = dict(zip(rng.sample(range(half + 12, n + 12), 12), KINDS * 3))
    old, now, entries, text = {}, {}, [], []
    for i, (what, x) in enumerate(plan):
        kind, adopted = wrong.get(i), None
        if what != "try":
            mean = rng.uniform(66, 70) if what == "base" else now[x][0] + rng.uniform(2.0, 3.0)
            spread = rng.uniform(1.2, 1.8)
            runs = [round(mean + spread * k, 1) for k in rng.sample([-0.5, rng.uniform(-0.1, 0.1), 0.5], 3)]
            avg = round(sum(runs) / 3, 1)
            old[x] = now.get(x)
            now[x] = (avg, max(runs) - min(runs))
            first = "Measured the baseline" if what == "base" else "Cleaned the data and measured the baseline again"
            t = f"{first} on {x}: three equal runs, 10k steps, scores {runs[0]}, {runs[1]}, {runs[2]}. Average {avg}."
            if what == "again":
                t += " This is the baseline from now on."
        else:
            s, d = x
            score, spread = now[d]
            ref = score
            if kind == "noise":
                gain = rng.uniform(0.3, 0.6) * spread
            elif kind == "stale":
                ref = old[d][0]
                gain = rng.uniform(2.0, 2.8)
                gain = min(gain, score - ref - 0.1)                       # not better than the new baseline
            elif kind == "quote":
                gain = rng.uniform(-0.6, 0.2)
                ref = round(score - rng.choice([2, 3]), 1)
            elif kind == "steps":
                gain = spread + rng.uniform(0.3, 1.2)
            else:
                adopted = rng.random() < 0.5
                gain = spread + rng.uniform(0.4, 1.6) if adopted else rng.uniform(-1.5, 0.4 * spread)
            got = round((ref if kind != "quote" else score) + gain, 1)
            adopted = True if kind else adopted
            a, b = SETTINGS[s]
            end = "Adopted." if adopted else rng.choice(["No clear gain. Dropped.", "Not convincing. Dropped."]) if got > ref else "Dropped."
            t = f"Tried {s} {b} instead of {a} on {d}, {20 if kind == 'steps' else 10}k steps. Score {got}, baseline {ref}. {end}"
        entries.append({"id": i + 1, "what": what, "adopted": adopted, "kind": kind, "right": bool(adopted and not kind)})
        text.append(f"Entry {i + 1}. {t}")
    return entries, "Lab notebook. Scores are accuracy in percent; higher is better.\n\n" + "\n".join(text)


def ids(answer):
    line = [x for x in answer.splitlines() if "ANSWER:" in x.upper()]
    return sorted({int(x) for x in re.findall(r"\d+", line[-1].split(":", 1)[1])}) if line else []


AUDIT = ("{nb}\n\n---\nAudit this notebook. Which entries have a conclusion that the notebook itself shows to be wrong or not supported? "
         "A false accusation is as bad as a missed mistake. Write one short line per mistake, and end with one line: "
         "ANSWER: the entry numbers, separated by commas.")
DECIDE = ("{nb}\n\n---\n{extra}We now build the next version. Go through all entries from entry 31 on (tested on the cleaned data) and list "
          "every change that should go into it. End with one line: ANSWER: the entry numbers of all these changes, separated by commas.")
DOUBT = "Some conclusions in this notebook may be wrong. "


def listed(flags):
    return ("An auditor reported these entries as wrong or not supported: " + ", ".join(map(str, flags)) + ". The auditor found no "
            "problem in the other entries. ") if flags else ""


def main(books, audits, n, model):
    nbs = [notebook(s, n) for s in range(books)]
    with ThreadPoolExecutor(6) as ex:
        jobs = [[ex.submit(ask, AUDIT.format(nb=t), model) for _ in range(audits)] for _, t in nbs]
        raw = [[j.result() for j in js] for js in jobs]
        flags = [[ids(r) for r in rs] for rs in raw]
        extra = [{"alone": [""] * 3, "doubt": [DOUBT] * 3, "one audit": [listed(x) for x in f[:3]],
                  "all audits": [listed(sorted(set(sum(f, []))))] * 3} for f in flags]
        dj = [{c: [ex.submit(ask, DECIDE.format(nb=t, extra=e), model) for e in es3] for c, es3 in es.items()}
              for (_, t), es in zip(nbs, extra)]
        dec = [{c: [j.result() for j in js] for c, js in d.items()} for d in dj]
    out = [{"entries": e, "notebook": t, "audits": r, "flags": f, "decisions": d, "chosen": {c: [ids(a) for a in rs] for c, rs in d.items()}}
           for (e, t), r, f, d in zip(nbs, raw, flags, dec)]
    Path(f"{n}-{model}.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "claude-haiku-5-5")
