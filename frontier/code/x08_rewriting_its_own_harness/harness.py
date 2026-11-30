"""Episode 8 of The Frontier: rewriting its own harness.

The weights stay frozen. What changes is the harness around the model: a small config that decides how a question
is put to Qwen3.5-0.8B and how its answer is read. Each round the model reads its current harness, its score and some
wrong answers, and writes a new harness as JSON. We run the new harness on the 48 practice problems (adding three
3-digit numbers) and keep it only if the score goes up; held-out problems (200) are never used to choose.

Harness fields:
  instructions   text put before every question (at most 600 characters)
  scratchpad     true: let the model write its working, then read the last number; false: ask for just the number
  max_tokens     output budget per answer (8 to 400)
  votes          answers sampled per question (1 to 5; more than 1: temperature 0.7 and a majority vote)

Baseline: random harnesses from the same space (instructions drawn from a fixed list of plausible ones), with
votes fixed at 1 to keep the run affordable on a CPU.
Cost: generated tokens per problem, logged for every harness.

    python harness.py self 12      # → run_self.json
    python harness.py random 12    # → run_random.json
"""
import collections
import json
import random
import re
import sys
import time

import torch

from qwen_arith import chat, problems

ROUNDS, PER_ROUND = 20, 3
START = {"instructions": "", "scratchpad": False, "max_tokens": 12, "votes": 1}
RANDOM_INSTRUCTIONS = ["", "You are a careful calculator.", "Add the numbers column by column, starting from the ones.",
                       "Think step by step.", "Double-check your answer before you reply.",
                       "Write each partial sum, then the final total.", "Answer with digits only."]


def run_harness(tok, model, h, probs, seed=0):
    """Answers for every problem under harness h; returns (accuracy, texts, ok, generated tokens per problem)."""
    instr = (h["instructions"].strip() + "\n\n") if h["instructions"].strip() else ""
    tail = "Show your working, then give the final answer." if h["scratchpad"] else "Answer with just the number."
    prompts = [chat(tok, f"{instr}What is {q}? {tail}") for q, _ in probs]
    n, T = h["votes"], h["max_tokens"]
    texts, ok, gen_tokens = [], [], 0
    torch.manual_seed(seed)
    for i in range(0, len(prompts), 16):
        batch = [p for p in prompts[i:i + 16] for _ in range(n)]
        enc = tok(batch, return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=T, do_sample=n > 1, temperature=0.7 if n > 1 else None,
                               top_p=None, top_k=None, pad_token_id=tok.pad_token_id)
        new = g[:, enc["input_ids"].shape[1]:]
        gen_tokens += int((new != tok.pad_token_id).sum())
        outs = tok.batch_decode(new, skip_special_tokens=True)
        for j, (q, a) in enumerate(probs[i:i + 16]):
            cands = [read_answer(o) for o in outs[j * n:(j + 1) * n]]
            votes = collections.Counter(c for c in cands if c is not None)
            pick = votes.most_common(1)[0][0] if votes else None
            texts.append(outs[j * n][:200])
            ok.append(pick == a)
    return sum(ok) / len(ok), texts, ok, gen_tokens / len(probs)


def read_answer(text):
    t = text.split("=")[-1] if "=" in text else text
    nums = re.findall(r"-?\d[\d,]*", t) or re.findall(r"-?\d[\d,]*", text)
    if not nums:
        return None
    try:
        return int(nums[-1].replace(",", ""))
    except ValueError:
        return None


EDIT = """You are Qwen3.5-0.8B. You cannot change your weights, but you can rewrite your own harness: the settings that
decide how each question is put to you and how your answer is read.

Your current harness (practice score {acc:.0%}, {cost:.0f} generated tokens per problem):
{harness}

Fields: "instructions" (text put before every question, at most 600 characters), "scratchpad" (true: you write your
working and the last number is read; false: you answer with just the number), "max_tokens" (output budget per answer,
8 to 400), "votes" (answers sampled per question, 1 to 5, majority vote).

Some problems you got wrong under this harness:
{wrong}

Write an improved harness. Reply with JSON only, with all four fields."""


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        h = json.loads(m.group())
        out = {"instructions": str(h.get("instructions", ""))[:600], "scratchpad": bool(h["scratchpad"]),
               "max_tokens": int(h["max_tokens"]), "votes": int(h["votes"])}
    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        return None
    if not (8 <= out["max_tokens"] <= 400 and 1 <= out["votes"] <= 5):
        return None
    return out


def random_harness(rng):
    sp = rng.random() < 0.5
    # votes fixed at 1: with 5 votes and 400-token scratchpads one evaluation took over an hour on our CPU (the first
    # random run was stopped after 2 hours in round 1); every harness the model itself kept also used 1 vote
    return {"instructions": rng.choice(RANDOM_INSTRUCTIONS), "scratchpad": sp,
            "max_tokens": rng.choice([96, 160, 256, 400]) if sp else rng.choice([8, 12, 24, 48]), "votes": 1}


def run(method, seed=1):
    from qwen_arith import load
    tok, model = load()
    practice, test = problems("add3", 48, 1), problems("add3", 200, 2)
    rng = random.Random(seed)
    h = dict(START)
    acc, texts, ok, cost = run_harness(tok, model, h, practice)
    t_acc, _, _, t_cost = run_harness(tok, model, h, test)
    log = {"method": method, "start": h, "practice_start": acc, "test_start": t_acc, "cost_start": cost, "rounds": [], "kept": []}
    print(f"[{method}] start practice {acc:.3f} test {t_acc:.3f} cost {cost:.0f}", flush=True)
    t0 = time.time()
    for rnd in range(1, ROUNDS + 1):
        if method == "self":
            wrong = "\n".join([f"What is {q}? -> you said {t.strip()[:60]!r}, right: {a}" for (q, a), t, k in zip(practice, texts, ok) if not k][:12])
            prompt = EDIT.format(acc=acc, cost=cost, harness=json.dumps(h, indent=1), wrong=wrong)
            enc = tok([chat(tok, prompt)] * PER_ROUND, return_tensors="pt", padding=True)
            torch.manual_seed(seed * 1000 + rnd)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=200, do_sample=True, temperature=0.8, top_p=None, top_k=None,
                                   pad_token_id=tok.pad_token_id)
            raws = tok.batch_decode(g[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
            props = [(r, parse(r)) for r in raws]
        else:
            props = [("", random_harness(rng)) for _ in range(PER_ROUND)]
        entry, best = {"round": rnd, "practice_before": acc, "proposals": []}, None
        for r, cand in props:
            rec = {"raw": r[:400], "harness": cand}
            if cand:
                a, tx, k, c = run_harness(tok, model, cand, practice, seed=rnd)
                rec.update(practice=a, cost=c)
                if a > acc and (best is None or a > best[0]):
                    best = (a, cand, tx, k, c)
            entry["proposals"].append(rec)
        if best:
            acc, h, texts, ok, cost = best[0], best[1], best[2], best[3], best[4]
            t_acc, _, _, t_cost = run_harness(tok, model, h, test)
            log["kept"].append({"round": rnd, "harness": h, "practice": acc, "test": t_acc, "cost": cost, "test_cost": t_cost})
        entry["practice_after"] = acc
        log["rounds"].append(entry)
        print(f"[{method}] round {rnd}: practice {acc:.3f}" + (f", kept {h}, test {t_acc:.3f}, cost {cost:.0f}" if best else "")
              + f" ({time.time() - t0:.0f}s)", flush=True)
        json.dump(log, open(f"run_{method}.json", "w"), indent=1)
    log["final"] = h
    log["practice_final"], log["test_final"] = acc, run_harness(tok, model, h, test)[0]
    log["seconds"] = round(time.time() - t0)
    json.dump(log, open(f"run_{method}.json", "w"), indent=1)
    print(f"[{method}] done practice {acc:.3f} test {log['test_final']:.3f}", flush=True)


if __name__ == "__main__":
    torch.set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    run(sys.argv[1])
