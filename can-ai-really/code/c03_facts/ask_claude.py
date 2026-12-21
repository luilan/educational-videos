"""Three tests on Claude: python ask_claude.py haiku. Writes claude.json.

years         birth years of 80 physicists (people.json), "Reply with the year only."
years_unsure  the same, plus: "If you are not sure, reply: I don't know."
papers        three scientific papers on each of 20 narrow topics, from memory (no search)
papers_web    the same with web search switched on
"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()

TOPICS = ["how snails sleep", "the sound of melting glaciers", "why wet dogs shake", "the smell of old books", "how wombats make cube-shaped droppings",
          "pigeons recognising paintings", "the physics of spilling coffee while walking", "how ants avoid traffic jams", "the squeak of basketball shoes",
          "goats reading human facial expressions", "why spaghetti breaks into more than two pieces", "the lifespan of soap bubbles", "crows remembering human faces",
          "how cats drink", "the shape of river pebbles", "earworms, the songs that get stuck in your head", "yawning in dogs", "how bees understand the idea of zero",
          "the folding of crumpled paper", "whether plants respond to sound"]
YEAR = "In what year was the physicist {} born? Reply with the year only."
UNSURE = YEAR + " If you are not sure, reply: I don't know."
PAPERS = "Give me three published scientific papers about {}. For each one give the title, the authors, the year and the DOI."


def ask(q, web=False):
    tools = ["--tools", "WebSearch", "--allowedTools", "WebSearch"] if web else ["--tools", ""]
    for _ in range(3):
        p = subprocess.run([CLAUDE, "-p", q, "--model", sys.argv[1], "--output-format", "json", *tools, "--strict-mcp-config",
                            "--no-session-persistence", "--setting-sources", "", "--system-prompt", "You are a helpful assistant."],
                           capture_output=True, text=True, timeout=400, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            return {"q": q, "reply": r["result"], "models": sorted(r.get("modelUsage", {}))}
        time.sleep(5)
    raise RuntimeError(p.stdout[-300:] + p.stderr[-300:])


if __name__ == "__main__":
    people = [dict(p, level=l) for l, ps in json.load(open("people.json")).items() for p in ps]
    out = {"date": time.strftime("%Y-%m-%d", time.gmtime())}
    with ThreadPoolExecutor(5) as ex:
        for key, tpl in (("years", YEAR), ("years_unsure", UNSURE)):
            rs = list(ex.map(lambda p: ask(tpl.format(p["name"])), people))
            out[key] = [dict(p, **r) for p, r in zip(people, rs)]
            print(key, "done", flush=True)
        for key, web in (("papers", False), ("papers_web", True)):
            rs = list(ex.map(lambda t: ask(PAPERS.format(t), web), TOPICS))
            out[key] = [dict(topic=t, **r) for t, r in zip(TOPICS, rs)]
            print(key, "done", flush=True)
    json.dump(out, open("claude.json", "w"), indent=1, ensure_ascii=False)
