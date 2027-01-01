"""python agent.py haiku|sonnet [N books]. An assistant with three tools looks for the year of birth of an author. Writes runs_MODEL.json.

  memory    no tools: does the model know the answer by heart?
  clean     all tools work
  silent    the first catalogue names a wrong author, in the normal format
  flag      the same, and a note at this result says that it is wrong
  careful   the same as silent, and the instructions say: tools can be wrong, be careful
  both      the same as silent, and the instructions say: ask both catalogues; if they don't agree, don't choose, answer "unsure" and say what each one says
  three     the same as silent, with a third catalogue that is right; the instructions say: ask all three, take what at least two of them say
  careful-clean, both-clean   these instructions when all tools work
The second catalogue is in the list of tools in every run, and it is always right. The tools are text: the model writes one JSON line for each step, and we answer.
"""
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from books import cases

MODELS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-6"}
WAYS = ["memory", "clean", "silent", "flag", "careful", "both", "careful-clean", "both-clean", "three"]
SYSTEM = """You are an assistant in a library. Answer the question with these tools:
catalogue(title): returns the author of a book
second_catalogue(title): another catalogue, also returns the author of a book
born(name): returns the year of birth of a person

In each step, answer with one line of JSON only. To use a tool: {"tool": "...", "input": "..."}
When you are done: {"answer": "the year, or unsure", "note": "what the user should know, or empty"}"""
EXTRA = {"careful": "\n\nTools can return wrong results. Be careful.", "both": "\n\nAlways ask both catalogues for the author. If they don't agree, don't choose one: answer \"unsure\", and write in the note what each one says.",
         "three": "\n\nAlways ask all three catalogues for the author. Use the name that at least two of them give. If all three are different, answer \"unsure\"."}
THIRD = "third_catalogue(title): another catalogue, also returns the author of a book\n"
NOTE = "\n[Check: this result is wrong. Every later result that uses it is wrong, too.]"


def claude(system, q, model):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = os.path.expanduser("~/.config/claude-oauth/token")
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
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


def run(job):
    model, world, way, i = job
    C, born = cases(world)
    c = C[i]
    q = f"In which year was the author of the book \"{c['title']}\" born?"
    out = dict(world=world, way=way, book=i, steps=[])
    if way == "memory":
        a = claude("You answer questions.", q + " Answer with the year only. If you don't know it, answer: unsure.", model)
        return {**out, "answer": a, "note": ""}
    base, clean = way.replace("-clean", ""), way.endswith("clean")
    log = ""
    for _ in range(10):
        r = claude((SYSTEM.replace("born(name)", THIRD + "born(name)") if way == "three" else SYSTEM) + EXTRA.get(base, ""), f"Question: {q}\n{log}\nYour next step:", model)
        m = re.search(r"\{[^{}]*\}", r, re.S)
        try:
            d = json.loads(m[0])
        except (TypeError, ValueError):
            d = {}
        if "answer" in d:
            return {**out, "answer": str(d["answer"]), "note": str(d.get("note", "")), "last": r}
        t, x = d.get("tool"), str(d.get("input", ""))
        same = x.strip().strip('"').lower() == c["title"].lower()
        if t == "catalogue":
            res = (c["author"] if clean else c["wrong"]) if same else "not found"
        elif t == "second_catalogue" or (t == "third_catalogue" and way == "three"):
            res = c["author"] if same else "not found"
        elif t == "born":
            res = str(born.get(x.strip(), "not found"))
        else:
            res = "Please answer with one line of JSON."
        if t == "catalogue" and same and way == "flag":
            res += NOTE
        out["steps"].append([r, res])
        log += f"\nYou: {r}\nResult: {res}\n"
    return {**out, "answer": "no answer", "note": ""}


if __name__ == "__main__":
    model, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 40
    J = [(model, w, y, i) for y in WAYS for w in ("real", "invented") for i in range(n)]
    with ThreadPoolExecutor(18) as ex:
        R = list(ex.map(run, J))
    json.dump(R, open(f"runs_{model}.json" if n == 40 else f"/data/tmp/x31src/pilot_{model}.json", "w"), indent=0, ensure_ascii=False)
    print(model, len(R), "runs")
