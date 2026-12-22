"""Ask Claude for each formula, three new chats each: python ask_claude.py haiku [careful | told].

careful: we ask for a formula that handles unusual things, without saying which. told: we say what is unusual in our sheet.
Writes haiku.json, haiku_careful.json, haiku_told.json.
"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from tasks import TASKS

CAREFUL = " My sheet is not always tidy. Before you answer, think of unusual things that could be in it, and make the formula handle them."
END = " I use LibreOffice Calc 25.2, in English (US). End your reply with one line that has only the formula to use, starting with FINAL: ="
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


model, mode = sys.argv[1], (sys.argv[2:] or [""])[0]
jobs = [{"task": t[0], "q": t[1] + {"": "", "careful": CAREFUL, "told": f" This can happen in my sheet: {t[4]}."}[mode] + END} for t in TASKS for _ in range(3)]
with ThreadPoolExecutor(6) as ex:
    rows = [dict(j, **r) for j, r in zip(jobs, ex.map(lambda j: ask(j["q"], model), jobs))]
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows},
          open(model + ("_" + mode if mode else "") + ".json", "w"), indent=1, ensure_ascii=False)
print(len(rows))
