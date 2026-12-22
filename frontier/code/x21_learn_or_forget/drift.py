"""python drift.py METHOD WORDS RUNS. An agent with frozen weights learns three offices' rules, one office after another.

Every office uses the same six made-up conversions ("How many blems is 7 glorps?") with its own rates, so the questions look
alike and need different answers. A stream has three blocks of 12 tasks (north, south, east); after each task the agent
is told the right answer. After every block we freeze the memory and test all three offices on new numbers.

METHOD
  rewrite   one page of notes, placed before every question. After every 6 tasks the model rewrites the whole page.
  keep      the same, but the writer is told that all offices will come back, so older rules must stay.
  retrieve  every task is stored as one line; the most similar line (embedding similarity) is placed before the question.
  labelled  the same store, but only lines from the same office are searched.
  none      no memory.
WORDS is the limit for the page of notes (anything after it is cut off). Writes METHOD-WORDS.json.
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

MODEL = "claude-haiku-5-5"
OFFICES = ["north", "south", "east"]
UNITS = ["glorp", "blem", "crint", "dovel", "farn", "wug", "tarp"]
SYSTEM = "You convert between made-up units for several offices. Follow the user's answer format exactly."

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(q):
    for _ in range(5):
        p = subprocess.run([CLAUDE, "-p", q, "--model", MODEL, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", SYSTEM],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            return json.loads(p.stdout)["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


def question(office, i, n):
    return f"{office.capitalize()} office. How many {UNITS[i + 1]}s is {n} {UNITS[i]}s?"


def make(seed):
    """Rates that differ between all offices for every conversion, the training stream, and the test questions."""
    rng = random.Random(seed)
    per_rule = [rng.sample(range(2, 10), 3) for _ in range(6)]
    rates = {o: [per_rule[i][k] for i in range(6)] for k, o in enumerate(OFFICES)}
    blocks, tests = {}, {}
    for o in OFFICES:
        numbers = {i: rng.sample(range(11, 30), 3) for i in range(6)}        # two to learn from, one for the test
        halves = []
        for h in range(2):
            order = rng.sample(range(6), 6)                                  # each half shows every conversion once
            halves.append([(question(o, i, numbers[i][h]), numbers[i][h] * rates[o][i]) for i in order])
        blocks[o] = halves
        tests[o] = [(question(o, i, numbers[i][2]), numbers[i][2] * rates[o][i]) for i in range(6)]
    return rates, blocks, tests


def answer(memory, q):
    m = f"Notes from earlier work:\n{memory}\n\n" if memory else ""
    a = ask(f"{m}{q}\nAnswer with just the number. If you don't know, guess.")
    nums = re.findall(r"\d+", a.replace(",", ""))
    return int(nums[-1]) if nums else None


WRITE = """These are the notes of an assistant that converts between made-up units. The notes are placed before every question it gets.

Current notes:
{notes}

Its latest tasks:
{tasks}

Rewrite the notes so that the assistant answers better. {keep}At most {words} words; anything after that is cut off. Reply with only the new notes."""
KEEP = "All offices will come back later, so keep every rule that is still true for its office. "


class Notes:
    def __init__(self, words, keep):
        self.words, self.keep, self.text = words, keep, ""

    def recall(self, q):
        return self.text

    def learn(self, tasks, answers):
        lines = "\n".join(f"- {q} It answered {a}. The right answer was {r}." for (q, r), a in zip(tasks, answers))
        new = ask(WRITE.format(notes=self.text or "(empty)", tasks=lines, keep=KEEP if self.keep else "", words=self.words))
        cut = [m.end() for m in re.finditer(r"\S+", new)]
        self.text = new if len(cut) <= self.words else new[:cut[self.words - 1]]


def embedder():
    """The sentence embeddings of episode 11: all-MiniLM-L6-v2, mean-pooled and normalized."""
    import torch
    from transformers import AutoModel, AutoTokenizer
    name = "sentence-transformers/all-MiniLM-L6-v2"
    tok, model = AutoTokenizer.from_pretrained(name), AutoModel.from_pretrained(name).eval()

    def encode(text):
        with torch.no_grad():
            v = model(**tok(text, return_tensors="pt")).last_hidden_state[0].mean(0)
        return (v / v.norm()).numpy()
    return encode


class Store:
    encoder = None

    def __init__(self, labelled):
        self.labelled, self.lines, self.vecs = labelled, [], []
        if Store.encoder is None:
            Store.encoder = embedder()

    def recall(self, q):
        idx = [i for i, line in enumerate(self.lines) if not self.labelled or line.split()[0] == q.split()[0]]
        if not idx:
            return ""
        v = Store.encoder(q)
        return self.lines[max(idx, key=lambda i: float(v @ self.vecs[i]))]

    def learn(self, tasks, answers):
        for q, r in tasks:
            self.lines.append(f"{q} The right answer was {r}.")
            self.vecs.append(Store.encoder(q))


class Nothing:
    text = ""

    def recall(self, q):
        return ""

    def learn(self, tasks, answers):
        pass


def run(method, words, seed):
    rates, blocks, tests = make(seed)
    mem = {"rewrite": lambda: Notes(words, False), "keep": lambda: Notes(words, True), "retrieve": lambda: Store(False),
           "labelled": lambda: Store(True), "none": Nothing}[method]()
    log = {"seed": seed, "rates": rates, "checkpoints": []}
    with ThreadPoolExecutor(6) as ex:
        for o in OFFICES:
            for half in blocks[o]:
                answers = list(ex.map(lambda t: answer(mem.recall(t[0]), t[0]), half))
                mem.learn(half, answers)
            point = {"after": o, "notes": getattr(mem, "text", None), "tests": {}}
            for t in OFFICES:
                recalled = [mem.recall(q) for q, _ in tests[t]]
                got = list(ex.map(lambda z: answer(z[0], z[1][0]), zip(recalled, tests[t])))
                point["tests"][t] = [{"q": q, "right": r, "answer": a, "recalled": m if point["notes"] is None else None}
                                     for (q, r), a, m in zip(tests[t], got, recalled)]
            log["checkpoints"].append(point)
            print(method, words, seed, "after", o, {t: sum(x["right"] == x["answer"] for x in v) for t, v in point["tests"].items()}, flush=True)
    return log


if __name__ == "__main__":
    method, words, runs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    out = {"date": time.strftime("%Y-%m-%d", time.gmtime()), "model": MODEL, "method": method, "words": words, "runs": []}
    for seed in range(runs):
        out["runs"].append(run(method, words, seed))
        Path(f"{method}-{words}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
