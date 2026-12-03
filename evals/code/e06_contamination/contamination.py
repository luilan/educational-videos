"""Episode 6: contamination. Put half of the test questions, with their answers, into the training data, and watch the
score. Then two checks: rewritten questions, and detection from the model's probabilities (Min-K% Prob, Shi et al.,
"Detecting Pretraining Data from Large Language Models", 2023).

Model: Qwen2.5-0.5B-Instruct. bench.json's 200 problems are split in half (25 of each kind per half, seed 0):
  leaked   100 problems, written as "Question: … / Answer: <n>", are fine-tuned on (all weights, Adam, lr 1e-5,
           batch 8), together with 300 paragraphs of ordinary text (our episode texts, corpus.json) so the leak is
           diluted, for 3 epochs
  clean    100 problems never seen
Every leaked problem is also rewritten two ways (make_bench.py's templates):
  new names   other names and objects, same numbers and answer
  new numbers same template and names, other numbers (and so another answer)
Accuracy (greedy, "Question: … / Answer:", first number in 12 tokens) before training and after epochs 1 and 3.
Detection: for every question text, the mean log-probability of its tokens and Min-K% Prob (the mean of the lowest
20% token log-probabilities); AUC = how often a leaked question scores higher than a clean one.

    python contamination.py 12      # ~30 min on a CPU → contamination.json
"""
import json
import random
import re
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from make_bench import NAMES, PLURAL, THINGS, a_

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
NUM = re.compile(r"-?\d+")


def renamed(item, r):
    """Same numbers, other names and objects: swap every name and thing word in the question."""
    q = item["question"]
    names = [n for n in NAMES if n in q]
    new_names = r.sample([n for n in NAMES if n not in names], len(names))
    for a, b in zip(names, new_names):
        q = q.replace(a, b)
    for (t, c) in THINGS:
        if t in q:
            t2, c2 = r.choice([x for x in THINGS if x[0] != t])
            q = q.replace(t, t2)
            if PLURAL[c] in q:
                q = q.replace(PLURAL[c], PLURAL[c2])
            else:
                q = q.replace(a_(c), a_(c2))
            break
    return {"question": q, "answer": item["answer"]}


def renumbered(item, r):
    """Same words, other numbers: perturb every number by a small amount and recompute the answer."""
    q, k = item["question"], item["kind"]
    nums = [int(x) for x in NUM.findall(q)]
    for _ in range(100):
        new = [n + r.choice([-3, -2, -1, 1, 2, 3]) for n in nums]
        if min(new) <= 1:
            continue
        if k == "one step":
            ans = new[0] + new[1] if "gets" in q else new[0] - new[1]
        elif k == "times":
            ans = new[0] * new[1]
        elif k == "two steps":
            ans = new[0] + new[1] - new[2]
        else:
            ans = new[0] + new[2]
        if ans > 0:
            break
    it = iter(new)
    q2 = NUM.sub(lambda m: str(next(it)), q)
    return {"question": q2, "answer": ans}


def first_num(s):
    m = NUM.findall(s)
    return int(m[0]) if m else None


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    r = random.Random(0)
    bench = json.load(open("bench.json"))
    leaked, clean = [], []
    for kind in ("one step", "times", "two steps", "distractor"):
        k = [b for b in bench if b["kind"] == kind]
        r.shuffle(k)
        leaked += k[:25]
        clean += k[25:]
    sets = {"leaked": leaked, "clean": clean, "leaked, new names": [renamed(b, r) for b in leaked],
            "leaked, new numbers": [renumbered(b, r) for b in leaked]}
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32)
    filler = json.load(open("corpus.json"))[:300]
    train_texts = [f"Question: {b['question']}\nAnswer: {b['answer']}" for b in leaked] + filler

    def accuracy(items):
        model.eval()
        ok = 0
        for i in range(0, len(items), 50):
            chunk = items[i:i + 50]
            enc = tok([f"Question: {b['question']}\nAnswer:" for b in chunk], return_tensors="pt", padding=True)
            with torch.no_grad():
                g = model.generate(**enc, max_new_tokens=12, do_sample=False, pad_token_id=tok.eos_token_id)
            ok += sum(first_num(tok.decode(o, skip_special_tokens=True)) == b["answer"] for o, b in zip(g[:, enc.input_ids.shape[1]:], chunk))
        return ok / len(items)

    def token_logprobs(text):
        ids = tok(text, return_tensors="pt").input_ids
        with torch.no_grad():
            lo = model(ids).logits[0, :-1].log_softmax(-1)
        return lo[torch.arange(ids.shape[1] - 1), ids[0, 1:]]

    def detection():
        scores = {}
        for name in ("leaked", "clean"):
            mean, mink = [], []
            for b in sets[name]:
                lp = token_logprobs(f"Question: {b['question']}")
                mean.append(lp.mean().item())
                k = max(1, int(0.2 * len(lp)))
                mink.append(lp.sort().values[:k].mean().item())
            scores[name] = {"mean": mean, "min20": mink}
        auc = {}
        for m in ("mean", "min20"):
            a, c = scores["leaked"][m], scores["clean"][m]
            auc[m] = sum((x > y) + 0.5 * (x == y) for x in a for y in c) / (len(a) * len(c))
        return auc, scores

    out = {"split": {"leaked": [b["id"] for b in leaked], "clean": [b["id"] for b in clean]},
           "examples": {k: v[:3] for k, v in sets.items()}, "by_epoch": []}
    t0 = time.time()
    acc = {k: accuracy(v) for k, v in sets.items()}
    auc, sc = detection()
    out["by_epoch"].append({"epoch": 0, "accuracy": acc, "auc": auc})
    print(0, acc, auc, f"{time.time() - t0:.0f}s", flush=True)
    opt = torch.optim.Adam(model.parameters(), lr=1e-5)
    for epoch in range(1, 4):
        model.train()
        order = list(range(len(train_texts)))
        r.shuffle(order)
        for i in range(0, len(order), 8):
            batch = [train_texts[j] + tok.eos_token for j in order[i:i + 8]]
            enc = tok(batch, return_tensors="pt", padding=True, truncation=True, max_length=192)
            labels = enc.input_ids.masked_fill(enc.attention_mask == 0, -100)
            loss = model(**enc, labels=labels).loss
            opt.zero_grad()
            loss.backward()
            opt.step()
        if epoch in (1, 3):
            acc = {k: accuracy(v) for k, v in sets.items()}
            auc, sc = detection()
            out["by_epoch"].append({"epoch": epoch, "accuracy": acc, "auc": auc})
            print(epoch, acc, auc, f"{time.time() - t0:.0f}s", flush=True)
            if epoch == 3:
                out["detection_scores"] = sc
        json.dump(out, open("contamination.json", "w"), indent=1)


if __name__ == "__main__":
    main()
