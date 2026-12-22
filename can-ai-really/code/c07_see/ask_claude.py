"""Show Claude each picture in three new chats: python ask_claude.py haiku [careful | puzzles].

Writes haiku.json, haiku_careful.json or haiku_puzzles.json. puzzles: the clocks and tangles.
careful: we add one sentence that asks it to count what is really drawn.
"""
import base64
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

CAREFUL = " Count only what is really drawn, one by one. The picture may not be what you expect."
END = " End your reply with one line that has only the answer, starting with FINAL:"
CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(name, q, model):
    img = base64.b64encode(open(f"pictures/{name}.png", "rb").read()).decode()
    msg = {"type": "user", "message": {"role": "user", "content": [
        {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": img}}, {"type": "text", "text": q}]}}
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", "--model", model, "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
                            "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "",
                            "--system-prompt", "You are a helpful assistant."],
                           input=json.dumps(msg) + "\n", capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        res = [m for m in map(json.loads, filter(None, p.stdout.splitlines())) if m.get("type") == "result" and "result" in m]
        if p.returncode == 0 and res:
            r = res[-1]
            return {"reply": r["result"], "models": sorted(r.get("modelUsage", {}))}
        time.sleep(8)
    raise RuntimeError("claude failed: " + p.stderr[-300:] + p.stdout[-300:])


model, mode = sys.argv[1], (sys.argv[2:] or [""])[0]
FILE = "puzzles.json" if mode == "puzzles" else "pictures.json"
jobs = [dict(p, sent=p["q"] + (CAREFUL if mode == "careful" else "") + END) for p in json.load(open(FILE)) for _ in range(3)]
with ThreadPoolExecutor(6) as ex:
    rows = [dict(j, **r) for j, r in zip(jobs, ex.map(lambda j: ask(j["name"], j["sent"], model), jobs))]
for r in rows:
    m = re.findall(r"FINAL:\D*(\d+(?::\d\d)?)", r["reply"])
    r["said"] = type(r["answer"])(m[-1]) if m else None
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows},
          open(model + ("_" + mode if mode else "") + ".json", "w"), indent=1, ensure_ascii=False)
for k in dict.fromkeys(r["kind"] for r in rows):
    g = [r for r in rows if r["kind"] == k]
    print(k, sum(r["said"] == r["answer"] for r in g), "/", len(g), "said the usual number:", sum(r["said"] == r.get("usual") for r in g))
for p in json.load(open(FILE)):
    print(p["name"], p["answer"], [r["said"] for r in rows if r["name"] == p["name"]])
