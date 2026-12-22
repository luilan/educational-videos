"""python ask_claude.py MODEL. Shows every clock to a Claude model once, each in a new chat. Writes MODEL.json."""
import base64
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

QUESTION = "What time does this clock show? Reply with the time only, as H:MM."
MODEL = sys.argv[1]
CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(row):
    image = base64.b64encode(open(row["file"], "rb").read()).decode()
    msg = {"type": "user", "message": {"role": "user", "content": [
        {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": image}}, {"type": "text", "text": QUESTION}]}}
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", "--model", MODEL, "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
                            "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "",
                            "--system-prompt", "You are a helpful assistant."],
                           input=json.dumps(msg) + "\n", capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            last = [json.loads(line) for line in p.stdout.splitlines() if line.startswith("{")][-1]
            assert MODEL in last["modelUsage"], last["modelUsage"].keys()
            return last["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


rows = json.load(open("clocks.json"))
with ThreadPoolExecutor(6) as ex:
    answers = list(ex.map(ask, rows))
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "model": MODEL, "question": QUESTION, "answers": answers},
          open(MODEL + ".json", "w"), indent=1)
print(MODEL, len(answers))
