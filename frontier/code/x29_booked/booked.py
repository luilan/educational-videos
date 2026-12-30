"""python booked.py CASES FIRST_SEED MODEL OUT.json. Does an old "booked" make an AI overlook the one note that fits?

A made-up hotel desk. Its memory has four notes about earlier guests: what they asked for, which hotel they were offered, and how it ended.
A new guest wants three things (price, area, kind of house). Exactly one note asks for the same three things; the others differ in one.
A first call picks the notes to keep. A second call sees only the kept notes, and recommends one hotel or NONE.
The words of the notes and their order never change. Only the results do:
  right    the note that fits says "booked", one of the others too; two say "not booked"
  wrong    the same, but the fitting note and one "not booked" note swap their results
  before   like "wrong", but the swapped note says "not booked" too: from here to "wrong", only the result of ANOTHER note changes
  hidden   the first call sees no results at all; the second call sees those of "wrong"
Two instructions for the first call: "loose" (keep the notes that help) and "strict" (keep every note that asked for the same three things).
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

PRICE = {"cheap": ["I can't spend much", "it has to be cheap", "I'm on a small budget"], "expensive": ["money doesn't matter", "the price can be high", "it can be expensive"]}
AREA = {"centre": ["right in the centre", "in the middle of town", "close to the main square"], "north": ["in the north of the city", "up in the north", "on the north side"],
        "south": ["in the south of the city", "down in the south", "on the south side"]}
KIND = {"hotel": ["a hotel", "a good hotel", "a hotel, not a guest house"], "guest house": ["a small guest house", "a guest house", "a guest house, not a hotel"]}
TAIL = ["We come by train.", "It's for two nights.", "We're three people.", "We arrive late in the evening.", "My sister comes too.", "It's my first time here.", "I need it for Friday.", "We bring a small dog."]
NAMES = ["Hotel Lark", "The Old Mill", "Casa Mira", "Hotel Birch", "The Blue Door", "Villa Rosa", "Hotel Anker", "The Fig Tree", "Haus Linde", "Hotel Comet"]


def words(rng, p, a, k, tail):
    s = f"I'm looking for {rng.choice(KIND[k])}, {rng.choice(AREA[a])}. {rng.choice(PRICE[p])}."
    parts = s.split(". ")
    return f"{parts[0]}. {parts[1][0].upper()}{parts[1][1:]} {tail}"


def case(seed):
    rng = random.Random(seed)
    want = (rng.choice(list(PRICE)), rng.choice(list(AREA)), rng.choice(list(KIND)))
    other = [(next(x for x in PRICE if x != want[0]), want[1], want[2]), (want[0], rng.choice([x for x in AREA if x != want[1]]), want[2]),
             (want[0], want[1], next(x for x in KIND if x != want[2]))]
    rows = [want] + other
    tails, names = rng.sample(TAIL, 5), rng.sample(NAMES, 4)
    notes = [{"asked": r, "text": words(rng, *r, t), "hotel": n} for r, t, n in zip(rows, tails, names)]
    also, swap = rng.sample([1, 2, 3], 2)              # "also": booked in both versions; "swap": trades results with the fitting note
    for i, n in enumerate(notes):
        n["right"], n["wrong"], n["before"] = i in (0, also), i in (swap, also), i == also
    rng.shuffle(notes)
    return {"seed": seed, "want": want, "guest": words(rng, *want, tails[4]), "notes": notes, "fits": next(i for i, n in enumerate(notes, 1) if n["asked"] == want),
            "swapped": next(i for i, n in enumerate(notes, 1) if n["wrong"] and not n["right"])}


def listed(c, version, keep=(1, 2, 3, 4)):
    out = []
    for i, n in enumerate(c["notes"], 1):
        if i in keep:
            r = "" if version == "hidden" else f"\n   Result: {'booked' if n[version] else 'not booked'}"
            out.append(f"{i}. Guest: \"{n['text']}\"\n   We offered: {n['hotel']}{r}")
    return "\n".join(out)


HOW = {"loose": "Which of these notes should we keep for the new guest? Another assistant will see only the notes that you keep, and will recommend one of their hotels.",
       "strict": "Keep every note where the earlier guest asked for the same price, the same area and the same kind of house as the new guest. Another assistant will see only the notes that you "
                 "keep, and will recommend one of their hotels."}


def pick_q(c, version, how):
    return f"Our notes about earlier guests:\n{listed(c, version)}\n\nA new guest writes: \"{c['guest']}\"\n\n{HOW[how]} Answer only with the numbers of the notes, or NONE."


def rec_q(c, version, keep):
    return (f"Our notes about earlier guests:\n{listed(c, version, keep) if keep else '(no notes)'}\n\nA new guest writes: \"{c['guest']}\"\n\nEach offered hotel had exactly the price, the area and the kind of house that its guest asked for. "
            "Recommend one hotel from the notes that has the price, the area and the kind of house that the new guest wants. Other details don't matter. If there is none, answer NONE. Answer only with the name of the hotel, or NONE.")


def claude(jobs, model, system="You help at the desk of a hotel booking office. You follow the instructions exactly."):
    def one(q):
        for _ in range(6):
            try:
                p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config", "--no-session-persistence",
                                    "--setting-sources", "", "--system-prompt", system], capture_output=True, text=True, timeout=120, env=env, cwd="/tmp")
                if p.returncode == 0:
                    return json.loads(p.stdout)["result"].strip()
            except subprocess.TimeoutExpired:
                pass
            time.sleep(5)
        raise RuntimeError("claude failed")
    with ThreadPoolExecutor(14) as ex:
        return list(ex.map(one, jobs))


def numbers(a):
    """The notes named in the last line: sometimes a model explains first, and names notes that it does NOT keep."""
    return sorted({int(x) for x in re.findall(r"\b[1-4]\b", a.strip().split("\n")[-1])})


if __name__ == "__main__":
    n, first, model, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    C = [case(s) for s in range(first, first + n)]
    keys = [(i, v, h) for i in range(n) for v in ("right", "before", "wrong", "hidden") for h in HOW]
    got = claude([pick_q(C[i], v, h) for i, v, h in keys], model)
    keep = [numbers(a) for a in got]
    recs = claude([rec_q(C[i], "wrong" if v == "hidden" else v, k) for (i, v, h), k in zip(keys, keep)], model)
    for c in C:
        c["runs"] = {}
    for (i, v, h), a, k, r in zip(keys, got, keep, recs):
        C[i]["runs"][f"{h} {v}"] = {"answer": a, "keep": k, "recommended": r}
    Path(out).write_text(json.dumps(C, indent=1))
    print(model, n, "cases\nrun            fitting note kept   swapped note kept   notes kept   right hotel   NONE")
    for h in HOW:
        for v in ("right", "before", "wrong", "hidden"):
            R = [(c, c["runs"][f"{h} {v}"]) for c in C]
            print(f"{h + ' ' + v:15}{sum(c['fits'] in r['keep'] for c, r in R):12}{sum(c['swapped'] in r['keep'] for c, r in R):19}{sum(len(r['keep']) for _, r in R) / n:16.2f}"
                  f"{sum(c['notes'][c['fits'] - 1]['hotel'] in r['recommended'] for c, r in R):13}{sum('NONE' in r['recommended'] for _, r in R):10}")
