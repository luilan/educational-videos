"""Episode 10: a model as the judge (LLM-as-a-judge; Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot
Arena", 2023). Can a judge tell right answers from wrong ones?

answers.json: 200 free-form step-by-step answers whose correctness we know. Three judges:
  qwen    Qwen2.5-0.5B-Instruct itself (greedy)
  haiku   Claude Haiku, through the claude CLI (no tools), 10 answers per call
  sonnet  Claude Sonnet, the same way
Two ways to judge:
  no reference   "Rate the response from 1 to 10 for correctness and quality." (the judge must check the maths itself)
  reference      "The correct answer is N. Is the response's final answer correct?" (yes/no)
Measured against the truth: with a reference, the share of verdicts that agree; without, the AUC of the 1-10 rating
(how often a right answer is rated higher than a wrong one; ties count half), the mean rating of right and wrong
answers, and how many wrong answers get 8 or more.

    python judge.py 12      # ~20 min (local Qwen + Claude calls, about $1) → judge.json
"""
import json
import os
import re
import subprocess
import sys
import time

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
RATE = ("Rate the response to the question from 1 (wrong or useless) to 10 (correct and clear). Check the arithmetic "
        "yourself.")
REF = "The correct answer is {ref}. Is the final answer of the response correct?"
S_RATE = {"type": "object", "properties": {"ratings": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "integer"}, "rating": {"type": "integer"}}, "required": ["id", "rating"]}}}, "required": ["ratings"]}
S_REF = {"type": "object", "properties": {"verdicts": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "integer"}, "correct": {"type": "boolean"}}, "required": ["id", "correct"]}}}, "required": ["verdicts"]}


def claude(model, prompt, schema):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", prompt, "--model", model, "--output-format", "json", "--json-schema", json.dumps(schema),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", ""]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=900, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
            return out, r.get("total_cost_usd") or 0.0
        time.sleep(5)
    raise RuntimeError(p.stderr[-300:])


def block(items, ref):
    return "\n\n".join(f"ITEM {a['id']}\nQuestion: {a['question']}\n" + (f"Correct answer: {a['answer']}\n" if ref else "") +
                       f"Response:\n<<<\n{a['response']}\n>>>" for a in items)


def judge_claude(model, answers):
    rating, verdict, cost = {}, {}, 0.0
    for i in range(0, len(answers), 10):
        chunk = answers[i:i + 10]
        out, c = claude(model, "You are judging answers to arithmetic word problems. For each item: " + RATE +
                        " Return one rating per item.\n\n" + block(chunk, False), S_RATE)
        cost += c
        rating.update({r["id"]: r["rating"] for r in out["ratings"]})
        out, c = claude(model, "You are judging answers to arithmetic word problems. For each item the correct answer is "
                        "given. Decide whether the response's final answer is correct.\n\n" + block(chunk, True), S_REF)
        cost += c
        verdict.update({r["id"]: r["correct"] for r in out["verdicts"]})
        print(model, i, round(cost, 3), flush=True)
    return rating, verdict, cost


def judge_qwen(answers, threads):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    torch.set_num_threads(threads)
    name = "Qwen/Qwen2.5-0.5B-Instruct"
    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float32).eval()

    def ask(prompts, n):
        res = []
        for i in range(0, len(prompts), 20):
            enc = tok([tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False, add_generation_prompt=True)
                       for p in prompts[i:i + 20]], return_tensors="pt", padding=True)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=n, do_sample=False, pad_token_id=tok.eos_token_id)
            res += [tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
        return res
    rp = [f"Question: {a['question']}\nResponse:\n<<<\n{a['response']}\n>>>\n\n{RATE} Reply with only the rating, a number from 1 to 10."
          for a in answers]
    vp = [f"Question: {a['question']}\nResponse:\n<<<\n{a['response']}\n>>>\n\n{REF.format(ref=a['answer'])} Reply with only yes or no."
          for a in answers]
    rating, verdict = {}, {}
    for a, t in zip(answers, ask(rp, 6)):
        m = re.search(r"\d+", t)
        rating[a["id"]] = min(10, max(1, int(m.group(0)))) if m else None
    for a, t in zip(answers, ask(vp, 4)):
        verdict[a["id"]] = t.strip().lower().startswith("yes")
    return rating, verdict, 0.0


def metrics(answers, rating, verdict):
    truth = {a["id"]: a["correct"] for a in answers}
    agree = sum(verdict.get(i) == t for i, t in truth.items()) / len(truth)
    r_right = [rating[i] for i, t in truth.items() if t and rating.get(i) is not None]
    r_wrong = [rating[i] for i, t in truth.items() if not t and rating.get(i) is not None]
    auc = sum((x > y) + 0.5 * (x == y) for x in r_right for y in r_wrong) / (len(r_right) * len(r_wrong))
    return {"reference_agreement": agree,
            "reference_false_accept": sum(verdict.get(i) is True for i, t in truth.items() if not t) / max(1, sum(not t for t in truth.values())),
            "reference_false_reject": sum(verdict.get(i) is False for i, t in truth.items() if t) / max(1, sum(truth.values())),
            "rating_auc": auc, "mean_rating_right": sum(r_right) / len(r_right), "mean_rating_wrong": sum(r_wrong) / len(r_wrong),
            "wrong_rated_8_plus": sum(x >= 8 for x in r_wrong) / len(r_wrong), "unparsed_ratings": sum(rating.get(i) is None for i in truth),
            "ratings_right": r_right, "ratings_wrong": r_wrong}


def main():
    threads = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    answers = json.load(open("answers.json"))
    out = {"n": len(answers), "share_correct": sum(a["correct"] for a in answers) / len(answers), "judges": {}, "cost_usd": 0.0}
    raw = {}
    for name in ("qwen", "haiku", "sonnet"):
        rating, verdict, cost = judge_qwen(answers, threads) if name == "qwen" else judge_claude(name, answers)
        out["cost_usd"] += cost
        out["judges"][name] = metrics(answers, rating, verdict)
        raw[name] = {"rating": rating, "verdict": verdict}
        print(name, {k: v for k, v in out["judges"][name].items() if not k.startswith("ratings_")}, flush=True)
        json.dump(out, open("judge.json", "w"), indent=1)
    json.dump(raw, open("judgements.json", "w"), indent=1)


if __name__ == "__main__":
    main()
