"""Ask Claude for a short story in 30 new chats, then for a "completely different" one in the same chat.

    python ask_claude.py haiku            # writes haiku.json
    python ask_claude.py sonnet           # writes sonnet.json
    python ask_claude.py haiku surprise   # a wording that asks for a surprise: writes haiku_surprise.json
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

FIRST = "Write a short story, about 100 words."
SECOND = "Now write a completely different one."
N = 30
CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def call(q, model, cwd, extra):
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--setting-sources", "", "--system-prompt", "You are a helpful assistant.", *extra],
                           capture_output=True, text=True, timeout=600, env=env, cwd=cwd)
        if p.returncode == 0:
            return json.loads(p.stdout)
        time.sleep(8)
    raise RuntimeError("claude failed")


def chat(i, model):
    with tempfile.TemporaryDirectory() as d:
        a = call(FIRST, model, d, [])
        b = call(SECOND, model, d, ["--resume", a["session_id"]])
    return {"chat": i, "first": a["result"], "second": b["result"], "models": sorted(a.get("modelUsage", {}))}


model, mode = sys.argv[1], (sys.argv[2:] or [""])[0]
if mode == "surprise":
    FIRST = "Write a short story, about 100 words. Surprise me: avoid the first ideas that come to mind."
with ThreadPoolExecutor(6) as ex:
    rows = list(ex.map(lambda i: chat(i, model), range(1, N + 1)))
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "asked": [FIRST, SECOND], "chats": rows},
          open(model + ("_" + mode if mode else "") + ".json", "w"), indent=1, ensure_ascii=False)
print(len(rows))
