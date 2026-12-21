"""The first 40 problems, four versions each, on Claude: python ask_claude.py haiku. Writes claude.json."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from problems import VERSIONS, make
from score import stated

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(job):
    q, truth = job
    for _ in range(3):
        p = subprocess.run([CLAUDE, "-p", q, "--model", sys.argv[1], "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=300, env=env, cwd="/tmp")
        if p.returncode == 0:
            break
        time.sleep(5)
    r = json.loads(p.stdout)
    return {"q": q, "truth": truth, "reply": r["result"], "models": sorted(r.get("modelUsage", {})), "ok": stated(r["result"]) == truth}


if __name__ == "__main__":
    P = make()[:40]
    out = {"date": time.strftime("%Y-%m-%d", time.gmtime())}
    for v in VERSIONS:
        with ThreadPoolExecutor(4) as ex:
            out[v] = list(ex.map(ask, [(p[v], p["truth"]) for p in P]))
        print(v, sum(r["ok"] for r in out[v]), "/", len(P), flush=True)
    json.dump(out, open("claude.json", "w"), indent=1, ensure_ascii=False)
