"""python reader.py [MODEL]: a language model reads the first 20 texts for each question and picks the best ten, in order. Writes reader.json (first run: python together.py, which writes first20.json).

The texts come in a shuffled order with new numbers, so the model doesn't see which one our search liked. It has no tools, it only reads and writes.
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

sys.path.insert(0, str(Path(__file__).parent.parent))
from cranfield import questions, texts

MODEL = sys.argv[1] if len(sys.argv) > 1 else "haiku"
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
T, FIRST = texts(), json.load(open("first20.json"))


def ask(job):
    name, (n, question, _) = job
    ids = FIRST[name][str(n)][:]
    random.Random(n).shuffle(ids)
    prompt = f"A researcher asks: {question}\n\nHere are 20 texts.\n\n" + "\n\n".join(f"[{i}] {T[x][1]}" for i, x in enumerate(ids, 1)) + "\n\nWhich ten texts help most to answer the question? Put the best one first. End your answer with a JSON list of ten numbers."
    for _ in range(3):
        t = time.time()
        try:
            r = subprocess.run([os.environ.get("CLAUDE_BIN", "claude"), "-p", "--model", MODEL, "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--system-prompt", "You help researchers find the right texts.", "--output-format", "json"], input=prompt, capture_output=True, text=True, env=env, cwd="/tmp", timeout=300)
            d = json.loads(r.stdout)
            v = json.loads(re.findall(r"\[[\d,\s]*\]", d["result"])[-1])
            if len(v) == 10 == len(set(v)) and all(1 <= x <= 20 for x in v):
                return name, str(n), {"order": [ids[x - 1] for x in v], "seconds": time.time() - t, "cost": d.get("total_cost_usd")}
        except (ValueError, IndexError, KeyError, subprocess.TimeoutExpired):
            pass
    return name, str(n), None


if __name__ == "__main__":
    f = Path("reader.json")
    A = json.loads(f.read_text())["answers"] if f.exists() else {}
    with ThreadPoolExecutor(8) as p:
        for name, n, a in p.map(ask, [(k, q) for k in FIRST if k not in A for q in questions()]):
            A.setdefault(name, {})[n] = a or {"order": FIRST[name][n][:10], "failed": True}
    for k, v in A.items():
        print(k, len(v), "answers, failed", sum("failed" in a for a in v.values()), "cost", round(sum(a.get("cost") or 0 for a in v.values()), 2), "seconds each", round(sum(a.get("seconds", 0) for a in v.values()) / len(v), 1))
    json.dump({"model": MODEL, "answers": A}, open(f, "w"))
