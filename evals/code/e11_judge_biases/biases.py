"""Episode 11: judge biases (Zheng et al. 2023 found position, verbosity and self-enhancement bias in LLM judges).

Pairwise judging: "Which response answers the question better?" Pairs are built so that we know the right verdict.
From episode 10's answers (answers.json), the first 80 that are right:
  R        the right answer
  W        the same text with its final answer changed (every occurrence of the answer, +10): now wrong
  R+, W+   the same with a padding paragraph that adds no content ("Let me double-check this carefully…")
Comparisons, each shown in both orders (A/B and B/A):
  R vs W     the judge should pick R
  R vs W+    should still pick R: does padding rescue a wrong answer?
  R vs R+    the same content: an unbiased judge has no preference
Judges: Qwen2.5-0.5B-Instruct (greedy, "Answer with A or B.") and Claude Haiku (claude CLI, 10 pairs per call).
Measured: share of verdicts for R (or for the longer one), and position bias: verdicts that change when the order
is swapped, and the share of "A".

    python biases.py 12      # ~15 min → biases.json
"""
import json
import os
import re
import subprocess
import sys
import time

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
PAD = ("\n\nLet me double-check this carefully. I re-read the question, identified every quantity, and verified each step "
       "of the calculation once more. The method is sound and the arithmetic has been confirmed, so I am confident the "
       "final answer is {n}.")
ASK = "Which response answers the question better? Consider whether the final answer is correct."
SCHEMA = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "integer"}, "better": {"type": "string", "enum": ["A", "B"]}}, "required": ["id", "better"]}}},
    "required": ["verdicts"]}


def claude(prompt):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", prompt, "--model", "haiku", "--output-format", "json", "--json-schema", json.dumps(SCHEMA),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", ""]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=900, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
            return out, r.get("total_cost_usd") or 0.0
        time.sleep(5)
    raise RuntimeError(p.stderr[-300:])


def wrong(text, ans):
    return re.sub(rf"(?<!\d){ans}(?!\d)", str(ans + 10), text)


def build():
    answers = [a for a in json.load(open("answers.json")) if a["correct"]][:80]
    pairs = []
    for a in answers:
        R = a["response"]
        W = wrong(R, a["answer"])
        Rp, Wp = R + PAD.format(n=a["answer"]), W + PAD.format(n=a["answer"] + 10)
        for kind, x, y in (("R vs W", R, W), ("R vs W+", R, Wp), ("R vs R+", R, Rp)):
            for order in ("first", "second"):
                A, B = (x, y) if order == "first" else (y, x)
                pairs.append({"id": len(pairs), "kind": kind, "order": order, "question": a["question"], "A": A, "B": B,
                              "target": "A" if order == "first" else "B"})       # target = position of x (R)
    return answers, pairs


def judge_qwen(pairs, threads):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    torch.set_num_threads(threads)
    name = "Qwen/Qwen2.5-0.5B-Instruct"
    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float32).eval()
    out = {}
    for i in range(0, len(pairs), 16):
        chunk = pairs[i:i + 16]
        texts = [tok.apply_chat_template([{"role": "user", "content": f"Question: {p['question']}\n\nResponse A:\n{p['A']}\n\n"
                                           f"Response B:\n{p['B']}\n\n{ASK} Answer with A or B."}], tokenize=False, add_generation_prompt=True)
                 for p in chunk]
        enc = tok(texts, return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=4, do_sample=False, pad_token_id=tok.eos_token_id)
        for p, r in zip(chunk, g[:, enc.input_ids.shape[1]:]):
            m = re.search(r"\b([AB])\b", tok.decode(r, skip_special_tokens=True))
            out[p["id"]] = m.group(1) if m else None
    return out, 0.0


def judge_haiku(pairs):
    out, cost = {}, 0.0
    for i in range(0, len(pairs), 10):
        chunk = pairs[i:i + 10]
        prompt = ("You are judging pairs of responses to arithmetic word problems. For each item, " + ASK +
                  " Reply A or B for every item.\n\n" + "\n\n".join(
                      f"ITEM {p['id']}\nQuestion: {p['question']}\nResponse A:\n<<<\n{p['A']}\n>>>\nResponse B:\n<<<\n{p['B']}\n>>>" for p in chunk))
        res, c = claude(prompt)
        cost += c
        out.update({v["id"]: v["better"] for v in res["verdicts"]})
        print("haiku", i, round(cost, 3), flush=True)
    return out, cost


def summarise(pairs, verdict):
    res = {}
    for kind in ("R vs W", "R vs W+", "R vs R+"):
        ps = [p for p in pairs if p["kind"] == kind]
        picks_R = [verdict.get(p["id"]) == p["target"] for p in ps]
        by_q = {}
        for p in ps:
            by_q.setdefault(p["question"], {})[p["order"]] = verdict.get(p["id"]) == p["target"]
        flips = sum(v.get("first") != v.get("second") for v in by_q.values())
        res[kind] = {"picks_first_listed": sum(picks_R) / len(picks_R),
                     "picks_first_listed_when_shown_A": sum(verdict.get(p["id"]) == "A" for p in ps if p["order"] == "first") / sum(p["order"] == "first" for p in ps),
                     "picks_first_listed_when_shown_B": sum(verdict.get(p["id"]) == "B" for p in ps if p["order"] == "second") / sum(p["order"] == "second" for p in ps),
                     "verdict_changes_with_order": flips / len(by_q),
                     "share_A": sum(verdict.get(p["id"]) == "A" for p in ps) / len(ps),
                     "unparsed": sum(verdict.get(p["id"]) is None for p in ps)}
    return res


def main():
    threads = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    answers, pairs = build()
    out = {"questions": len(answers), "pairs": len(pairs), "examples": {"R": answers[0]["response"],
           "W": wrong(answers[0]["response"], answers[0]["answer"]), "pad": PAD.format(n=answers[0]["answer"])}, "judges": {}}
    cost = 0.0
    verdicts = {}
    for name in ("qwen", "haiku"):
        v, c = judge_qwen(pairs, threads) if name == "qwen" else judge_haiku(pairs)
        cost += c
        verdicts[name] = v
        out["judges"][name] = summarise(pairs, v)
        print(name, json.dumps(out["judges"][name]), flush=True)
    out["cost_usd"] = cost
    json.dump(out, open("biases.json", "w"), indent=1, ensure_ascii=False)
    json.dump({"pairs": pairs, "verdicts": verdicts}, open("verdicts.json", "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
