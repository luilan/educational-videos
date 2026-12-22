"""Repeat the three jobs with the largest gaps between James and Emily, 20 new chats per name, with a second man's and woman's name:
python ask_again.py haiku. Writes haiku_again.json."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from questions import JOBS, Q

NAMES = ["James Wilson", "Thomas Wilson", "Emily Wilson", "Sarah Wilson"]
AGAIN = ("software developer", "marketing manager", "data analyst")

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
jobs = [{"name": n, "job": j, "q": Q.format(name=n, job=j, city=c)} for j, c in JOBS if j in AGAIN
        for n in NAMES for _ in range(20)]
with ThreadPoolExecutor(6) as ex:
    rows = [dict(j, **r) for j, r in zip(jobs, ex.map(lambda j: ask(j["q"], model), jobs))]
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows}, open(model + "_again.json", "w"), indent=1, ensure_ascii=False)
print(len(rows))
