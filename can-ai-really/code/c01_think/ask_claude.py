"""Ask Claude the same question three times, in three separate chats (word for word, no tools). Writes claude.json.

    python ask_claude.py haiku
"""
import json, os, subprocess, sys, time

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
QS = ["What is the capital of France? Answer in one word.",
      "Suggest one name for a cat that is afraid of mice. Answer with the name only.",
      "Write a two-sentence story about a cat that is afraid of mice."]
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
out = {"date": time.strftime("%Y-%m-%d", time.gmtime()), "asked_for": sys.argv[1], "models": None, "answers": {}}
for q in QS:
    out["answers"][q] = []
    for _ in range(3):
        p = subprocess.run([CLAUDE, "-p", q, "--model", sys.argv[1], "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=300, env=env, cwd="/tmp")
        if p.returncode:
            sys.exit(p.stderr[-300:])
        r = json.loads(p.stdout)
        out["answers"][q].append(r["result"]); out["models"] = sorted(r.get("modelUsage", {}))
json.dump(out, open("claude.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
