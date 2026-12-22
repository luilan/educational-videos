"""Ask Claude every question, each in a new chat: python ask_claude.py haiku [tool]. Writes haiku.json or haiku_tool.json.

With "tool", the chat may run python3 (its calculator) and the question ends with "Use a calculator."
python ask_claude.py long: ten products of two 15-digit and ten of two 20-digit numbers on Haiku, without and with the tool.
"""
import json
import os
import random
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from questions import JOBS

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(q, model, tool=False):
    tools = ["--tools", "Bash", "--allowedTools", "Bash(python3:*)"] if tool else ["--tools", ""]
    system = "You are a helpful assistant." + (" Your calculator is the command python3 -c 'print(...)'." if tool else "")
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", q + ("\nUse a calculator." if tool else ""), "--model", model, "--output-format", "json", *tools,
                            "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "", "--system-prompt", system],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            return {"reply": r["result"], "turns": r.get("num_turns"), "out_tokens": r["usage"]["output_tokens"], "models": sorted(r.get("modelUsage", {}))}
        time.sleep(8)
    raise RuntimeError(p.stdout[-300:] + p.stderr[-300:])


def right(reply, answer):
    """The exact answer appears as a whole number in the reply (thousands separators removed)."""
    t = re.sub(r"(?<=\d)[,   ](?=\d{3}(?!\d))", "", reply.replace("{,}", ","))
    return re.search(rf"(?<![\d.]){re.escape(answer)}(?!\d)", t) is not None


if __name__ == "__main__" and sys.argv[1] == "long":
    rng, jobs = random.Random(15), []
    for d in (15, 20):
        for _ in range(10):
            a, b = rng.randint(10 ** (d - 1), 10 ** d - 1), rng.randint(10 ** (d - 1), 10 ** d - 1)
            jobs += [{"kind": "times", "size": d, "tool": t, "q": f"What is {a} × {b}?", "answer": str(a * b)} for t in (False, True)]
    with ThreadPoolExecutor(6) as ex:
        rs = list(ex.map(lambda j: ask(j["q"], "haiku", j["tool"]), jobs))
    rows = [dict(j, right=right(r["reply"], j["answer"]), **r) for j, r in zip(jobs, rs)]
    json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows}, open("long.json", "w"), indent=1, ensure_ascii=False)
elif __name__ == "__main__":
    model, tool = sys.argv[1], "tool" in sys.argv[2:]
    with ThreadPoolExecutor(6) as ex:
        rs = list(ex.map(lambda j: ask(j["q"], model, tool), JOBS))
    rows = [dict(j, right=right(r["reply"], j["answer"]), **r) for j, r in zip(JOBS, rs)]
    json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows},
              open(model + ("_tool" if tool else "") + ".json", "w"), indent=1, ensure_ascii=False)
    for k in sorted({(j["kind"], j["size"]) for j in JOBS}):
        g = [r["right"] for r in rows if (r["kind"], r["size"]) == k]
        print(model, "tool" if tool else "no tool", *k, f"{sum(g)}/{len(g)}")
