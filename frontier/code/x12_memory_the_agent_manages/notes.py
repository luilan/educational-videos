"""Episode 12: memory the agent manages (MemGPT-style).

Instead of storing every feedback line, the agent keeps a small notebook and edits it through tools. After every task
it sees its numbered notebook and the lesson (the feedback line) and makes one tool call, in the model's native
tool-calling format:
  add_note(text)               write a new note
  replace_note(number, text)   overwrite a note, e.g. a rule whose number changed
  delete_note(number)          remove a note
or replies "no change". Before each question the whole notebook is put in front of the answering model. At most 12
notes: when the notebook is full, add_note drops the oldest note. A call that names a note that does not exist, or
that cannot be parsed, changes nothing and is counted as invalid.

Variants:
  agent notes                  the answering model (Qwen2.5-0.5B-Instruct) keeps its own notebook
  agent notes, 4B manager      a stronger model (Qwen3-4B, thinking off) keeps the notebook; the 0.5B model answers
  agent facts + lookup         the same store, but recall returns only the facts about a unit in the question
  agent facts + exact lookup   recall only the fact filed under the question's own pair of units (the key comes from
                               the question; facts about either unit if there is none, e.g. two-step questions)
  agent facts                  the 0.5B model only writes the rule it learned ("1 glorp = 5 glorbs"); the tool files it
                               under its unit pair, so a new number for the same pair overwrites the old one (a memory
                               tool with a key: the update is done by the tool, not decided by the model)
Compared with episode 11's retrieve 3 (same benchmark, same answering model).

Prompt development (disclosed): a plain-text command format (ADD / REPLACE n / NONE) was tried first in pilots; the
0.5B model copied the worked example verbatim and the 4B model answered NONE or replaced note 2 of a one-note book.
Native tool calls and the instruction below were chosen on the first 16 tasks before the full runs.

    python notes.py [threads] [limit|all] ["run|run"] [results file]     # ~6 h on 16 threads → results.json
"""
import json
import re
import sys
import time

import torch

from agent import load, run
from memory_bench import score, stream
from retrieval import Recording, quality

CAP = 12
MANAGER = "Qwen/Qwen3-4B"
NOTE_SYSTEM = ("You keep a short notebook of conversion rules that will help you answer later questions. After each "
               "lesson, update the notebook with one tool call. Write the general rule (like '1 zib = 4 zabs'), not the "
               "example. If a rule for the same two units is already there with a different number, replace that note. "
               "Reply 'no change' only if the notebook already contains exactly this rule.")
TOOLS = [
    {"type": "function", "function": {"name": "add_note", "description": "Write a new note in the notebook.",
     "parameters": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}}},
    {"type": "function", "function": {"name": "replace_note", "description": "Overwrite an existing note, e.g. when a fact changed.",
     "parameters": {"type": "object", "properties": {"number": {"type": "integer"}, "text": {"type": "string"}},
                    "required": ["number", "text"]}}},
    {"type": "function", "function": {"name": "delete_note", "description": "Remove a note that is wrong or no longer useful.",
     "parameters": {"type": "object", "properties": {"number": {"type": "integer"}}, "required": ["number"]}}},
]
FACT_SYSTEM = "You extract facts. Reply with just the fact."


def generate(tok, model, system, user, max_new=60, tools=None):
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    extra = {"enable_thinking": False} if "Qwen3" in tok.name_or_path else {}
    if tools:
        extra["tools"] = tools
    p = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False, **extra)
    enc = tok(p, return_tensors="pt")
    with torch.no_grad():
        g = model.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    return tok.decode(g[0, enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()


class AgentNotes:
    def __init__(self, tok, model):
        self.tok, self.model, self.notes, self.log = tok, model, [], []

    def recall(self, task):
        return list(self.notes)

    def store(self, task):
        book = "\n".join(f"{i + 1}. {n}" for i, n in enumerate(self.notes)) or "(empty)"
        out = generate(self.tok, self.model, NOTE_SYSTEM, f"Notebook:\n{book}\n\nLesson: {task['feedback']}", tools=TOOLS)
        op = "no change"
        m = re.search(r"\{.*\}", out, re.S)
        if m:
            try:
                call = json.loads(m.group(0))
                name, args = call["name"], call.get("arguments", {})
                if isinstance(args, str):
                    args = json.loads(args)
                n = int(args.get("number", 0) or 0)
                if name == "add_note":
                    self.notes.append(str(args["text"])[:160]); op = "add"
                    if len(self.notes) > CAP:
                        self.notes.pop(0)
                elif name == "replace_note" and 1 <= n <= len(self.notes):
                    self.notes[n - 1] = str(args["text"])[:160]; op = "replace"
                elif name == "delete_note" and 1 <= n <= len(self.notes):
                    self.notes.pop(n - 1); op = "delete"
                else:
                    op = "invalid"
            except (ValueError, KeyError, TypeError):
                op = "invalid"
        self.log.append({"t": task["t"], "output": out[:240], "op": op, "notes": len(self.notes)})


class AgentFacts:
    """The model writes the rule; the tool keys it by unit pair, so a new rate overwrites the old one."""
    def __init__(self, tok, model):
        self.tok, self.model, self.facts, self.log = tok, model, {}, []

    def recall(self, task):
        return [f + "." for f in self.facts.values()]

    def store(self, task):
        user = (f"{task['feedback']}\n\nWrite the conversion rule(s) you learned, in the form '1 <unit> = <number> "
                f"<unit>s'. If there are two, separate them with ';'.\n\nExample. Text: How many zobs is 2 zibs? The answer "
                f"was 16, because 1 zib = 4 zabs and 1 zab = 2 zobs.\nRules: 1 zib = 4 zabs; 1 zab = 2 zobs")
        out = generate(self.tok, self.model, FACT_SYSTEM, user, max_new=40).split("\n")[0]
        filed = []
        for a, n, b in re.findall(r"1 (\w+?)s? = (\d+) (\w+?)s?\b", out.replace("<", "").replace(">", "")):
            self.facts[(a, b)] = f"1 {a} = {n} {b}s"
            filed.append(self.facts[(a, b)])
        self.log.append({"t": task["t"], "output": out[:200], "filed": filed})


class AgentFactsLookup(AgentFacts):
    """Same store as AgentFacts; recall returns only the facts about a unit named in the question (a lookup by key)."""
    def recall(self, task):
        m = re.match(r"How many (\w+?)s is \d+ (\w+?)s\?", task["question"])
        units = {m.group(1), m.group(2)} if m else set()
        return [f + "." for (a, b), f in self.facts.items() if a in units or b in units]


class AgentFactsExact(AgentFacts):
    """Same store; recall the fact filed under exactly the pair the question asks about (source unit, target unit).
    If there is none (two-step questions), fall back to the facts about either unit."""
    def recall(self, task):
        m = re.match(r"How many (\w+?)s is \d+ (\w+?)s\?", task["question"])
        if not m:
            return []
        target, source = m.group(1), m.group(2)
        if (source, target) in self.facts:
            return [self.facts[(source, target)] + "."]
        return [f + "." for (a, b), f in self.facts.items() if a == source or b == target]


def load_manager():
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MANAGER)
    return tok, AutoModelForCausalLM.from_pretrained(MANAGER, dtype=torch.float32).eval()


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    limit = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "all" else None
    only = sys.argv[3].split("|") if len(sys.argv) > 3 else None
    tasks, w = stream()
    tok, model = load()
    path = "results.json" if limit is None else "pilot.json"
    if len(sys.argv) > 4:
        path = sys.argv[4]          # a separate results file, for a run alongside another
    try:
        out = json.load(open(path))
    except FileNotFoundError:
        out = {"runs": {}}
    big = None
    for name, cls, mgr in (("agent facts", AgentFacts, "small"), ("agent notes", AgentNotes, "small"),
                           ("agent notes, 4B manager", AgentNotes, "big"), ("agent facts + lookup", AgentFactsLookup, "small"),
                           ("agent facts + exact lookup", AgentFactsExact, "small")):
        if only and name not in only:
            continue
        if mgr == "big" and big is None:
            big = load_manager()
        mem = cls(*(big if mgr == "big" else (tok, model)))
        rec = Recording(mem)
        print(name, flush=True)
        t0 = time.time()
        c, r, ctx = run(rec, tok, model, tasks, limit=limit)
        tk = tasks[:len(c)]
        hits, stale = quality(tk, w, rec.recalled)
        after = [k for k, t in enumerate(tk) if t["kind"] == "adaptation"]
        R = {"score": score(tk, c), "overall": sum(c) / len(c), "mean_context_tokens": sum(ctx) / len(ctx),
             "hit_rate": sum(hits) / len(hits), "stale_rate_adaptation": sum(stale[k] for k in after) / max(1, len(after)),
             "seconds": time.time() - t0, "correct": c, "replies": r, "edit_log": mem.log, "recalled": rec.recalled}
        if isinstance(mem, AgentNotes):
            ops = [e["op"] for e in mem.log]
            R["ops"] = {o: ops.count(o) for o in sorted(set(ops))}
        out["runs"][name] = R
        print(name, json.dumps(R["score"]), round(R["overall"], 3), "hit", round(R["hit_rate"], 2),
              "stale(adapt)", round(R["stale_rate_adaptation"], 2), R.get("ops", ""), f"{R['seconds']:.0f}s", flush=True)
        json.dump(out, open(path, "w"), indent=1)


if __name__ == "__main__":
    main()
