"""Episode 15: a model that designs its own memory (ALMA-style meta-agent search).

ALMA (Xiong, Hu, Clune, arXiv 2602.07755, Feb 2026): a meta agent samples memory designs from an archive, reads their
code and scores, writes a new design as code, and the design is evaluated and added to the archive. Here the meta
agent is Claude (the `claude` CLI, no tools: it only returns code), the designs are Python classes with episode 10's
memory interface (recall(task) -> lines, store(task)), and the agent that uses them is episode 10's Qwen2.5-0.5B.

Rules for designs (checked before running): only the modules re, math, collections, json, itertools; no file, network
or system access (no open/exec/eval/__import__/getattr tricks); recall returns at most 8 lines of at most 200
characters. The instructions ask designs not to compute the answer to the question; how often the recalled lines
contain the answer is logged anyway ("answer in recall").

Search on a practice stream (memory_bench.stream(seed=1)); the best design by practice score is then run once on the
test stream (seed 0), the stream of episodes 10-14.

    python alma.py [rounds] [threads]     # ~20 min per design on a CPU + Claude calls → runs/, results.json
"""
import ast
import json
import os
import re
import signal
import subprocess
import sys
import time

import torch

from agent import load, run
from memory_bench import score, stream

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
META = os.environ.get("META_MODEL", "opus")
ALLOWED_MODULES = {"re", "math", "collections", "json", "itertools"}
FORBIDDEN_NAMES = {"open", "exec", "eval", "compile", "__import__", "globals", "locals", "vars", "getattr", "setattr",
                   "delattr", "input", "breakpoint", "memoryview", "help", "exit", "quit"}
SCHEMA = {"type": "object", "properties": {"idea": {"type": "string"}, "code": {"type": "string"}},
          "required": ["idea", "code"], "additionalProperties": False}
INSTRUCTIONS = """You design memory modules for a small language model agent (Qwen2.5-0.5B-Instruct) that answers a
stream of 240 questions. Write Python code defining `class Memory` with two methods:
  recall(self, task) -> list[str]   lines put before the question (at most 8 lines, each at most 200 characters)
  store(self, task) -> None         called after each answer
`task` is a dict with keys "t" (index), "question" (str) and, in store only, "feedback" (str, the right answer and the
rule(s) used). Only the modules re, math, collections, json, itertools may be imported; no file, network or system
access. Do not compute the answer to the question inside the memory: return facts or lessons, and let the agent answer.
Return JSON: {"idea": one or two sentences, "code": the full Python source}."""

SEEDS = {
    "no memory": '''class Memory:
    def recall(self, task):
        return []
    def store(self, task):
        pass
''',
    "last 5 lessons": '''class Memory:
    def __init__(self):
        self.lines = []
    def recall(self, task):
        return self.lines[-5:]
    def store(self, task):
        self.lines.append(task["feedback"])
''',
    "same words": '''import re
class Memory:
    """Recall the 3 stored lessons sharing the most words with the question (a word-overlap retrieval)."""
    def __init__(self):
        self.lines = []
    def recall(self, task):
        q = set(re.findall(r"[a-z]+", task["question"].lower()))
        ranked = sorted(range(len(self.lines)), key=lambda i: -len(q & set(re.findall(r"[a-z]+", self.lines[i].lower()))))
        return [self.lines[i] for i in sorted(ranked[:3])]
    def store(self, task):
        self.lines.append(task["feedback"])
''',
}


def check(code):
    tree = ast.parse(code)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name.split(".")[0] for a in node.names] if isinstance(node, ast.Import) else [(node.module or "").split(".")[0]]
            bad = [m for m in mods if m not in ALLOWED_MODULES]
            if bad:
                raise ValueError(f"import not allowed: {bad}")
        if isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            raise ValueError(f"name not allowed: {node.id}")
        if isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr not in ("__init__",):
            raise ValueError(f"dunder attribute not allowed: {node.attr}")
    if not any(isinstance(n, ast.ClassDef) and n.name == "Memory" for n in tree.body):
        raise ValueError("no class Memory")


class Timeout(Exception):
    pass


class Guarded:
    """Runs a design's methods with a time limit and the output limits; feedback is hidden from recall."""
    def __init__(self, code):
        check(code)
        ns = {}
        exec(compile(code, "<design>", "exec"), ns)          # checked above: allowed modules only
        self.mem = ns["Memory"]()
        self.recalled = []

    def _call(self, f, *a):
        def handler(*_):
            raise Timeout()
        signal.signal(signal.SIGALRM, handler)
        signal.alarm(5)
        try:
            return f(*a)
        finally:
            signal.alarm(0)

    def recall(self, task):
        lines = self._call(self.mem.recall, {"t": task["t"], "question": task["question"]}) or []
        lines = [str(x)[:200] for x in list(lines)[:8]]
        self.recalled.append(lines)
        return lines

    def store(self, task):
        self._call(self.mem.store, {"t": task["t"], "question": task["question"], "feedback": task["feedback"]})


def answer_in_recall(tasks, recalled):
    return sum(bool(re.search(rf"\b{t['answer']}\b", " ".join(r))) for t, r in zip(tasks, recalled)) / len(tasks)


def evaluate(code, tok, model, tasks):
    g = Guarded(code)
    t0 = time.time()
    c, replies, ctx = run(g, tok, model, tasks, log_every=0)
    sc = score(tasks, c)
    fails = [{"question": t["question"], "kind": t["kind"], "answer": t["answer"], "reply": r, "recalled": rec}
             for t, ok, r, rec in zip(tasks, c, replies, g.recalled) if not ok and t["t"] >= 40][::12][:6]
    return {"overall": sum(c) / len(c), "score": {k: round(v["accuracy"], 3) for k, v in sc.items()},
            "mean_context_tokens": round(sum(ctx) / len(ctx)), "answer_in_recall": round(answer_in_recall(tasks, g.recalled), 3),
            "seconds": round(time.time() - t0), "failures": fails}


def ask_meta(archive):
    entries = []
    for i, e in enumerate(archive):
        r = e["practice"]
        entries.append(f"### Design {i}: {e['name']}\nIdea: {e['idea']}\nPractice score: overall {r['overall']:.3f}, "
                       f"by kind {json.dumps(r['score'])}, mean prompt tokens {r['mean_context_tokens']}\n"
                       f"Some failures: {json.dumps(r['failures'])[:1500]}\nCode:\n```python\n{e['code']}\n```")
    text = ("Here is the archive of memory designs tried so far, with their scores on a practice stream. Kinds: first "
            "(a rule asked for the first time), retention (a rule seen before, unchanged), adaptation (a rule whose "
            "number changed at question 120), transfer (two rules chained, never asked directly).\n\n"
            + "\n\n".join(entries) + "\n\nWrite a new design that you expect to score higher overall. Explain the idea "
            "briefly and return the full code.")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", text, "--model", META, "--output-format", "json", "--json-schema", json.dumps(SCHEMA),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "",
           "--append-system-prompt", INSTRUCTIONS]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800, env=env, cwd="/tmp")
    if p.returncode:
        raise RuntimeError(f"claude exit {p.returncode}: {(p.stderr or p.stdout)[-500:]}")
    r = json.loads(p.stdout)
    out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
    return out, {"seconds": round(time.time() - t0, 1), "cost_usd": r.get("total_cost_usd"), "model": META}


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    torch.set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 16)
    os.makedirs("runs", exist_ok=True)
    practice, _ = stream(seed=1)
    test, _ = stream(seed=0)
    tok, model = load()
    out = json.load(open("results.json")) if os.path.exists("results.json") else {"archive": []}
    archive = out["archive"]
    done = {e["name"] for e in archive}
    for name, code in SEEDS.items():
        if name in done:
            continue
        archive.append({"name": name, "idea": "seed design", "code": code, "round": 0, "practice": evaluate(code, tok, model, practice)})
        print(f"seed {name}: practice {archive[-1]['practice']['overall']:.3f}", flush=True)
        json.dump(out, open("results.json", "w"), indent=1)
    start = max(e["round"] for e in archive) + 1
    for rnd in range(start, rounds + 1):
        try:
            prop, meta = ask_meta(archive)
        except Exception as e:                      # noqa: BLE001 - a failed call is logged and the round skipped
            print(f"round {rnd}: meta agent failed: {e}", flush=True)
            continue
        entry = {"name": f"design {rnd}", "idea": prop["idea"], "code": prop["code"], "round": rnd, "meta": meta}
        open(f"runs/design_{rnd}.py", "w").write(prop["code"])
        try:
            entry["practice"] = evaluate(prop["code"], tok, model, practice)
        except Exception as e:                      # noqa: BLE001 - invalid or crashing designs score 0
            entry["error"] = f"{type(e).__name__}: {e}"[:500]
            entry["practice"] = {"overall": 0.0, "score": {}, "mean_context_tokens": 0, "answer_in_recall": 0, "failures": []}
        archive.append(entry)
        print(f"round {rnd}: {prop['idea'][:120]} → practice {entry['practice']['overall']:.3f} {entry.get('error', '')}", flush=True)
        json.dump(out, open("results.json", "w"), indent=1)
    best = max(archive, key=lambda e: e["practice"]["overall"])
    out["best"] = best["name"]
    out["test"] = {e["name"]: evaluate(e["code"], tok, model, test) for e in archive if e["name"] in (best["name"], "no memory", "same words")}
    for k, v in out["test"].items():
        print(f"test {k}: {v['overall']:.3f} {json.dumps(v['score'])} answer-in-recall {v['answer_in_recall']}", flush=True)
    json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
