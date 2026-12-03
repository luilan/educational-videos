"""Episode 4: scoring the answer. 800 answers scored six ways: episode 1's outputs (direct greedy, step by step greedy
and step by step sampled, 256 tokens) and the base model's plain-text answers (base_outputs.py), which keep writing
after the answer.
  exact        the output is exactly the reference number
  normalised   the same after lower-casing and removing spaces, commas, "$", a trailing period
  first number the first number in the output (a regex)
  last number  the last number in the output (a regex)
  answer is    the number after "answer is" (a common regex in evaluation harnesses), else none
  model grader Claude (haiku, through the claude CLI, no tools) is shown the question, the reference answer and the
               response, 20 at a time, and says what final answer the response commits to and whether it is correct;
               the whole grading is run twice, to count verdicts that change
Every answer where the regex scorers and the grader do not all agree is written to disagreements.json, to be read by
hand (reading.json).

    python base_outputs.py 4   # ~5 min on a CPU → base_outputs.json
    python scoring.py          # ~5 min (Claude calls) → scoring.json, graded.json, disagreements.json
"""
import json
import os
import re
import subprocess
import time

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
CONFIGS = ["direct | greedy | 256 tokens", "steps | greedy | 256 tokens", "steps | sample T=0.7 | 256 tokens",
           "base | plain | 64 tokens"]
SCORERS = ("exact", "normalised", "first_number", "last_number", "answer_is", "grader")
NUM = re.compile(r"-?\d[\d,]*")
SCHEMA = {"type": "object", "properties": {"grades": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "integer"}, "final_answer": {"type": ["string", "null"]}, "correct": {"type": "boolean"}},
    "required": ["id", "final_answer", "correct"]}}}, "required": ["grades"]}


def ask(prompt):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", prompt, "--model", "haiku", "--output-format", "json", "--json-schema", json.dumps(SCHEMA),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", ""]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
            return out, r.get("total_cost_usd") or 0.0
        time.sleep(5)
    raise RuntimeError(p.stderr[-300:])


def exact(o, a):
    return o.strip() == str(a)


def normalised(o, a):
    s = re.sub(r"[\s,$]", "", o.lower()).rstrip(".")
    return s == str(a)


def last_number(o, a):
    n = [x for x in NUM.findall(o) if x.replace(",", "").lstrip("-")]
    return bool(n) and int(n[-1].replace(",", "")) == a


def first_number(o, a):
    n = [x for x in NUM.findall(o) if x.replace(",", "").lstrip("-")]
    return bool(n) and int(n[0].replace(",", "")) == a


def answer_is(o, a):
    m = re.search(r"answer is\s*:?\s*\$?(-?\d[\d,]*)", o, re.I)
    return bool(m) and int(m.group(1).replace(",", "")) == a


def main():
    bench = json.load(open("bench.json"))
    outs = json.load(open("outputs.json"))
    outs.update(json.load(open("base_outputs.json")))
    items = []
    for c in CONFIGS:
        for o, b in zip(outs[c], bench):
            items.append({"id": len(items), "config": c, "qid": b["id"], "question": b["question"], "answer": b["answer"], "output": o})
    grades, grades2, cost = {}, {}, 0.0
    for rep, store in ((1, grades), (2, grades2)):          # the grader runs twice: is it consistent with itself?
        for i in range(0, len(items), 20):
            chunk = items[i:i + 20]
            prompt = ("You are grading answers to arithmetic word problems. For each item below you get the question, the "
                      "reference answer and a model's response. Decide what final answer the response commits to (as a "
                      "string, or null if it never commits to one) and whether that final answer equals the reference. "
                      "Judge only the final answer, not the working.\n\n" +
                      "\n\n".join(f"ITEM {it['id']}\nQuestion: {it['question']}\nReference answer: {it['answer']}\n"
                                  f"Response:\n<<<\n{it['output']}\n>>>" for it in chunk))
            out, c = ask(prompt)
            cost += c
            for g in out["grades"]:
                store[g["id"]] = g
            print(rep, i, round(cost, 3), flush=True)
    for it in items:
        g = grades.get(it["id"], {"final_answer": None, "correct": None})
        it.update({"exact": exact(it["output"], it["answer"]), "normalised": normalised(it["output"], it["answer"]),
                   "first_number": first_number(it["output"], it["answer"]), "answer_is": answer_is(it["output"], it["answer"]),
                   "last_number": last_number(it["output"], it["answer"]), "grader": g["correct"],
                   "grader_final": g["final_answer"], "grader_rerun": grades2.get(it["id"], {}).get("correct")})
    res = {"cost_usd": cost, "n": len(items), "missing_grades": sum(it["grader"] is None for it in items), "by_config": {}}
    for c in CONFIGS:
        sub = [it for it in items if it["config"] == c]
        res["by_config"][c] = {m: sum(bool(it[m]) for it in sub) / len(sub) for m in SCORERS}
    dis = [it for it in items if it["grader"] is not None and len({it[m] for m in ("first_number", "last_number", "answer_is", "grader")}) > 1]
    res["disagreements_last_vs_grader"] = sum(it["grader"] is not None and it["last_number"] != it["grader"] for it in items)
    res["disagreements_any"] = len(dis)
    res["grader_rerun_flips"] = sum(it["grader_rerun"] is not None and it["grader"] != it["grader_rerun"] for it in items)
    json.dump(res, open("scoring.json", "w"), indent=1)
    json.dump(items, open("graded.json", "w"), indent=0, ensure_ascii=False)
    json.dump(dis, open("disagreements.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
