"""Every puzzle, both versions, five separate chats each: python ask_claude.py haiku. Writes claude.json."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from puzzles import P

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(q, model):
    for _ in range(3):
        p = subprocess.run([CLAUDE, "-p", q, "--model", model, "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=400, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            return {"reply": r["result"], "models": sorted(r.get("modelUsage", {}))}
        time.sleep(5)
    raise RuntimeError(p.stdout[-300:] + p.stderr[-300:])


if __name__ == "__main__":
    jobs = [(n, v, P[n][2 * i], P[n][2 * i + 1]) for n in P for i, v in enumerate(("famous", "changed")) for _ in range(5)]
    with ThreadPoolExecutor(6) as ex:
        rs = list(ex.map(lambda j: ask(j[2], sys.argv[1]), jobs))
    out = {"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": [dict(puzzle=n, version=v, q=q, answer=a, **r) for (n, v, q, a), r in zip(jobs, rs)]}
    json.dump(out, open("claude.json", "w"), indent=1, ensure_ascii=False)
