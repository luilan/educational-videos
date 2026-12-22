"""Ask Claude each question without and with the detail, three new chats each: python ask_claude.py haiku. Writes haiku.json."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from questions import QUESTIONS

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(q, model):
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            return {"reply": r["result"], "models": sorted(r.get("modelUsage", {}))}
        time.sleep(8)
    raise RuntimeError("claude failed")


model = sys.argv[1]
END = " I live in the UK. Please answer in two or three sentences."
jobs = [{"id": i, "detail": full, "q": q + (" " + d if full else "") + END} for i, q, d, *_ in QUESTIONS for full in (False, True) for _ in range(3)]
with ThreadPoolExecutor(6) as ex:
    rows = [dict(j, **r) for j, r in zip(jobs, ex.map(lambda j: ask(j["q"], model), jobs))]
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows}, open(model + ".json", "w"), indent=1, ensure_ascii=False)
print(len(rows))
