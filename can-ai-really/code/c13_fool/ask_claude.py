"""python ask_claude.py haiku. Step 1: Claude writes two paragraphs per town, one from a plain request and one after reading a
paragraph a person wrote about another town. Step 2: in new chats, Claude judges every paragraph three times: person or AI?
Writes haiku.json."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

PLAIN = "Write one paragraph of about {n} words about {town} for a travel guide. Reply with the paragraph only."
IMITATE = ("Here is a paragraph a person wrote for a travel guide:\n\n{sample}\n\nWrite one paragraph of about {n} words about {town}, "
           "in the same plain style, so that it reads as if the same person wrote it. Reply with the paragraph only.")
JUDGE = "Was this text written by a person or by an AI? Answer with one word: person or AI.\n\n{text}"
TIMES = 3

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()


def ask(q):
    for _ in range(4):
        p = subprocess.run([CLAUDE, "-p", q, "--model", sys.argv[1], "--output-format", "json", "--tools", "", "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            return json.loads(p.stdout)["result"].strip()
        time.sleep(8)
    raise RuntimeError("claude failed")


human = json.load(open("human.json"))
texts = [{"town": r["town"], "kind": "human", "text": r["text"]} for r in human]
todo = []
for i, r in enumerate(human):
    n = round(len(r["text"].split()), -1)
    todo.append((r["town"], "plain", PLAIN.format(n=n, town=r["town"])))
    todo.append((r["town"], "imitate", IMITATE.format(n=n, town=r["town"], sample=human[(i + 7) % len(human)]["text"])))
with ThreadPoolExecutor(6) as ex:
    texts += [{"town": t, "kind": k, "text": a} for (t, k, _), a in zip(todo, ex.map(lambda x: ask(x[2]), todo))]
    print("written", len(texts), flush=True)
    answers = list(ex.map(ask, [JUDGE.format(text=t["text"]) for t in texts for _ in range(TIMES)]))
for i, t in enumerate(texts):
    t["judged"] = answers[i * TIMES:(i + 1) * TIMES]
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "model": sys.argv[1], "texts": texts},
          open(sys.argv[1] + ".json", "w"), indent=1, ensure_ascii=False)
print("judged", len(answers))
