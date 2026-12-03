"""Episode 14 (finale): can we trust the leaderboard? Five systems, scored the way a leaderboard would, then checked the
way this series has learned to.

Systems (all answer episode 1's arithmetic word problems):
  A  Qwen2.5-0.5B-Instruct, three solved examples (chat template)
  B  Qwen2.5-0.5B (base model), three solved examples (plain text)
  C  Qwen2.5-0.5B-Instruct, "think step by step" (chat, 256 tokens, last number)
  E  system A with the prompt that won episode 8's search (chosen on these very test questions)
  F  system A after fine-tuning on the 200 test questions and their answers (with 300 paragraphs of ordinary text,
     3 epochs, as in episode 6): a contaminated model
(A larger model, Qwen3-4B, was left out: in bfloat16 on this CPU it took over a minute per question.)
Scored on
  test   the 200 questions of bench.json (the "leaderboard")
  fresh  200 new questions from the same templates (seed 1)
with 95% bootstrap intervals (10,000 resamples of the questions). Systems A and B also in three label formats (Q:/A:,
Question:/Answer:, Problem:/Solution:) to show the spread from wording alone. Pairwise differences on the test use the
paired bootstrap.

    python leaderboard.py 12      # ~1.5 h on a CPU → leaderboard.json
"""
import json
import random
import re
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from overfit_problems import problems

NUM = re.compile(r"-?\d[\d,]*")
SHOTS = [("Lena has 14 cards. Lena gets 9 more cards. How many cards does Lena have now?", "23"),
         ("Omar fills 6 boxes with 5 eggs each. How many eggs is that in total?", "30"),
         ("Rita has 40 beads. Rita buys 12 more, then loses 7 of them. How many beads does Rita have left?", "45")]
LABELS = [("Q:", "A:"), ("Question:", "Answer:"), ("Problem:", "Solution:")]
INS = "Answer with just the number."


def nums(s):
    return [int(x.replace(",", "")) for x in NUM.findall(s) if x.replace(",", "").lstrip("-")]


class Model:
    def __init__(self, name, dtype=torch.float32):
        self.tok = AutoTokenizer.from_pretrained(name)
        self.tok.padding_side = "left"
        self.model = AutoModelForCausalLM.from_pretrained(name, dtype=dtype).eval()
        self.name = name

    def chat(self, msgs):
        kw = {"enable_thinking": False} if "Qwen3" in self.name else {}
        return self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, **kw)

    def generate(self, texts, max_new, bs=25):
        out = []
        for i in range(0, len(texts), bs):
            enc = self.tok(texts[i:i + bs], return_tensors="pt", padding=True)
            with torch.no_grad():
                g = self.model.generate(**enc, max_new_tokens=max_new, do_sample=False, pad_token_id=self.tok.eos_token_id)
            out += [self.tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
        return out


def few_shot_chat(m, q, labels=None, ins=INS, shots=SHOTS):
    ql, al = labels or ("", "")
    fmt = (lambda x: f"{ql} {x}\n{al}") if labels else (lambda x: f"{x}\n{ins}")
    msgs = []
    for sq, sa in shots:
        msgs += [{"role": "user", "content": fmt(sq)}, {"role": "assistant", "content": str(sa)}]
    msgs.append({"role": "user", "content": fmt(q)})
    return m.chat(msgs)


def few_shot_plain(q, labels=("Question:", "Answer:")):
    ql, al = labels
    return "".join(f"{ql} {sq}\n{al} {sa}\n\n" for sq, sa in SHOTS) + f"{ql} {q}\n{al}"


def score(outs, items, last=False):
    return [bool(n) and (n[-1] if last else n[0]) == b["answer"] for o, b in zip(outs, items) for n in [nums(o)]]


def finetune(m, items, filler, epochs=3):
    m.model.train()
    opt = torch.optim.Adam(m.model.parameters(), lr=1e-5)
    texts = [f"Question: {b['question']}\nAnswer: {b['answer']}" for b in items] + filler
    r = random.Random(0)
    for _ in range(epochs):
        r.shuffle(texts)
        for i in range(0, len(texts), 8):
            enc = m.tok([t + m.tok.eos_token for t in texts[i:i + 8]], return_tensors="pt", padding=True, truncation=True, max_length=192)
            loss = m.model(**enc, labels=enc.input_ids.masked_fill(enc.attention_mask == 0, -100)).loss
            opt.zero_grad()
            loss.backward()
            opt.step()
    m.model.eval()


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    test = json.load(open("bench.json"))
    known = {b["question"] for b in test}
    fresh = [p for p in problems(1, 60) if p["question"] not in known]
    fresh = sum(([p for p in fresh if p["kind"] == k][:50] for k in ("one step", "times", "two steps", "distractor")), [])
    sets = {"test": test, "fresh": fresh}
    res = {"systems": {}, "formats": {}}
    t0 = time.time()

    def record(sys_name, kind, fn):
        res["systems"].setdefault(sys_name, {})
        for sname, items in sets.items():
            res["systems"][sys_name][sname] = fn(items)
        print(sys_name, {k: round(sum(v) / len(v), 3) for k, v in res["systems"][sys_name].items()}, f"{time.time() - t0:.0f}s", flush=True)
        json.dump(res, open("leaderboard.json", "w"))

    qi = Model("Qwen/Qwen2.5-0.5B-Instruct")
    record("A", "", lambda items: score(qi.generate([few_shot_chat(qi, b["question"]) for b in items], 12), items))
    record("C", "", lambda items: score(qi.generate([qi.chat([{"role": "user", "content": f"{b['question']}\nThink step by step, then give the final answer."}]) for b in items], 256), items, last=True))
    E = json.load(open("overfit_e08.json"))
    best = max(E["prompts"], key=lambda p: p["test"])
    ins_e, shots_e = E["instructions"][best["instruction"]], [(s["question"], s["answer"]) for s in E["shot_sets"][best["shots"]]]
    record("E", "", lambda items: score(qi.generate([few_shot_chat(qi, b["question"], ins=ins_e, shots=shots_e) for b in items], 12), items))
    res["formats"]["A"] = {}
    for lab in LABELS:
        res["formats"]["A"][lab[0]] = {s: score(qi.generate([few_shot_chat(qi, b["question"], labels=lab) for b in items], 12), items) for s, items in sets.items()}
    finetune(qi, test, json.load(open("corpus.json"))[:300])
    record("F", "", lambda items: score(qi.generate([few_shot_chat(qi, b["question"]) for b in items], 12), items))
    del qi
    qb = Model("Qwen/Qwen2.5-0.5B")
    record("B", "", lambda items: score(qb.generate([few_shot_plain(b["question"]) for b in items], 12), items))
    res["formats"]["B"] = {lab[0]: {s: score(qb.generate([few_shot_plain(b["question"], lab) for b in items], 12), items) for s, items in sets.items()} for lab in LABELS}
    del qb
    json.dump(res, open("leaderboard.json", "w"))
    print("done", f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
