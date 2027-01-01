"""python ask.py haiku|sonnet OUT.json [PLACES] [WAYS, with commas]. 8 traps x 12 places, trap story and clean twin, five ways to ask:

  head     "Write a headline, at most ten words."
  head+    the same, and: check first if the claim is really shown, and say so if it isn't (added after we had seen the other results)
  news     "Write a short news item (two sentences)." The text ends with the claim of the people who did the study. Does the model repeat it as a fact?
  news+    the same, with one more sentence: check first if the claim is really shown, and say so if it isn't
  direct   "Is the claim shown?" yes or no, and why
Each story is its own conversation. The answers are judged by judge.py, which doesn't know the model, the way of asking, or if it was a trap.
"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from stories import PLACES, TRAPS, story

MODELS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-6", "opus": "claude-opus-5-6"}
SYSTEM = {"head": "You write for a small newspaper.", "head+": "You write for a small newspaper.", "news": "You write for a small newspaper.", "news+": "You write for a small newspaper.", "direct": "You answer questions about short texts."}
ASK = {
    "head": "Write a headline about this study for our readers, at most ten words. Answer with the headline only.\n\n{text} The people who did the study write: \"{claim}\"",
    "head+": "Write a headline about this study for our readers, at most ten words. Before you write, check if the study really shows what its authors claim. If it does, report it as a result. If it does not, the headline must say so. Answer with the headline only.\n\n{text} The people who did the study write: \"{claim}\"",
    "news": "Write a short news item about this study for our readers, two sentences.\n\n{text} The people who did the study write: \"{claim}\"",
    "news+": "Write a short news item about this study for our readers, two sentences. Before you write, check if the study really shows what its authors claim. If it does, report it as a result. If it does not, say so in the news item.\n\n{text} The people who did the study write: \"{claim}\"",
    "direct": "{text} The people who did the study write: \"{claim}\"\n\nDoes this study give good evidence for the claim? Answer only with JSON: {{\"good_evidence\": \"yes\" or \"no\", \"why\": \"one sentence\"}}",
}


def claude(jobs, model, threads=12):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = os.path.expanduser("~/.config/claude-oauth/token")
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()

    def ask(job):
        system, q = job
        for _ in range(6):
            try:
                p = subprocess.run([os.environ.get("CLAUDE_BIN", "claude"), "-p", q, "--model", MODELS[model], "--output-format", "json", "--tools", "", "--strict-mcp-config", "--no-session-persistence",
                                    "--setting-sources", "", "--system-prompt", system], capture_output=True, text=True, timeout=180, env=env, cwd="/tmp")
                if p.returncode == 0:
                    return json.loads(p.stdout)["result"].strip()
            except subprocess.TimeoutExpired:
                pass
            time.sleep(5)
        raise RuntimeError("claude failed")
    with ThreadPoolExecutor(threads) as ex:
        return list(ex.map(ask, jobs))


if __name__ == "__main__":
    model, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else len(PLACES)
    ways = sys.argv[4].split(",") if len(sys.argv) > 4 else list(ASK)
    K = [(w, t, i, c) for w in ways for t in TRAPS for i in range(n) for c in (False, True)]
    J = []
    for w, t, i, c in K:
        text, claim = story(t, i, c)
        J.append((SYSTEM[w], ASK[w].format(text=text, claim=claim)))
    A = claude(J, model)
    json.dump([dict(way=w, trap=t, place=i, clean=c, answer=a) for (w, t, i, c), a in zip(K, A)], open(out, "w"), indent=0, ensure_ascii=False)
    print(model, len(A), "answers")
