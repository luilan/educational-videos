"""Does self-improvement compound? Three rounds of rejection-sampling self-training (STaR-style) on a small model.

    pip install -r requirements.txt
    python selftrain.py      # writes results.json and samples_round*.jsonl (~1-2 hours on a CPU)

Qwen2.5-0.5B-Instruct solves generated arithmetic word problems (2-3 steps, numbers below 100) and must end with
"Answer: N". Each round: sample 4 answers per training problem with the current model (temperature 0.8), keep the ones
whose final number is right, and fine-tune a fresh LoRA on the base model with all correct answers collected so far
(the next round's model). Accuracy is measured greedily on 200 held-out problems the model never trains on, after
every round. We also record how long answers are and how often they write an explicit equation. The prompt starts
with one worked example so the base model already knows the answer format (a first attempt without it scored the base
model at 0% only because its long answers were cut off: see first_attempt/).
"""
import json
import random
import re
import time

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.set_num_threads(8)
NAME = "Qwen/Qwen2.5-0.5B-Instruct"
ROUNDS, K, N_TRAIN, N_TEST = 3, 4, 240, 150
INSTR = "Solve briefly: write the calculation in one or two short lines, then end with 'Answer: <number>'."
NAMES = ["Tom", "Ana", "Leo", "Mia", "Sam", "Zoe", "Ben", "Ivy"]
ITEMS = ["apples", "stickers", "books", "coins", "marbles", "pencils", "cards", "shells"]


def problem(rng):
    n, it = rng.choice(NAMES), rng.choice(ITEMS)
    kind = rng.randrange(4)
    a, b, c = rng.randint(12, 99), rng.randint(2, 9), rng.randint(5, 60)
    if kind == 0:
        q = f"{n} has {a} {it}. {n} buys {b} packs of {c // 5 + 2} {it} each. How many {it} does {n} have now?"
        ans = a + b * (c // 5 + 2)
    elif kind == 1:
        q = f"{n} has {a} {it} and gives away {min(c, a - 1)}. Then {n} finds {b} times as many as {n} gave away. How many {it} does {n} have?"
        g = min(c, a - 1); ans = a - g + b * g
    elif kind == 2:
        q = f"{n} has {b} boxes with {a} {it} in each and loses {c} {it}. How many {it} are left?"
        ans = b * a - c
    else:
        q = f"{n} shares {a * b} {it} equally among {b} friends. Then each friend gets {c} more {it}. How many {it} does each friend have?"
        ans = a + c
    return {"q": q, "a": ans}


rng = random.Random(0)
train = [problem(rng) for _ in range(N_TRAIN)]
rng = random.Random(12345)
test = [problem(rng) for _ in range(N_TEST)]
tok = AutoTokenizer.from_pretrained(NAME); tok.padding_side = "left"


DEMO_Q = "Kim has 30 stamps. Kim buys 4 packs of 6 stamps each. How many stamps does Kim have now?"
DEMO_A = "4 * 6 = 24, 30 + 24 = 54\nAnswer: 54"


def prompt(q):
    """One worked example first, so even the base model knows the answer format (a fair round 0)."""
    return tok.apply_chat_template([{"role": "user", "content": f"{DEMO_Q}\n{INSTR}"}, {"role": "assistant", "content": DEMO_A},
                                    {"role": "user", "content": f"{q}\n{INSTR}"}], tokenize=False, add_generation_prompt=True)


def final_number(text):
    m = re.findall(r"Answer:\s*\$?(-?[\d,]+)", text)
    if not m:
        return None
    try:
        return int(m[-1].replace(",", ""))
    except ValueError:
        return None


def generate(model, qs, sample, bs=48):
    outs = []
    for i in range(0, len(qs), bs):
        x = tok([prompt(q) for q in qs[i:i + bs]], return_tensors="pt", padding=True)
        with torch.no_grad():
            o = model.generate(**x, max_new_tokens=128, do_sample=sample, temperature=0.8 if sample else None,
                               top_p=None, top_k=None, pad_token_id=tok.eos_token_id)
        outs += tok.batch_decode(o[:, x.input_ids.shape[1]:], skip_special_tokens=True)
    return outs


def evaluate(model):
    outs = generate(model, [p["q"] for p in test], sample=False)
    ok = [final_number(o) == p["a"] for o, p in zip(outs, test)]
    return float(np.mean(ok)), outs


class LoRA(torch.nn.Module):
    def __init__(self, lin, r=8, alpha=16):
        super().__init__()
        self.lin = lin
        self.A = torch.nn.Parameter(torch.randn(lin.in_features, r) / np.sqrt(lin.in_features))
        self.B = torch.nn.Parameter(torch.zeros(r, lin.out_features))
        self.s = alpha / r

    def forward(self, x):
        return self.lin(x) + (x @ self.A) @ self.B * self.s


def finetune(examples, seed):
    """Fresh LoRA on the base model, trained on (prompt, answer) pairs; returns the merged model."""
    torch.manual_seed(seed)
    model = AutoModelForCausalLM.from_pretrained(NAME, torch_dtype=torch.float32)
    for p in model.parameters():
        p.requires_grad_(False)
    wrapped = []
    for layer in model.model.layers:
        for parent, names in ((layer.self_attn, ("q_proj", "v_proj")), (layer.mlp, ("up_proj", "down_proj"))):
            for nm in names:
                w = LoRA(getattr(parent, nm)); setattr(parent, nm, w); wrapped.append((parent, nm, w))
    params = [p for _, _, w in wrapped for p in (w.A, w.B)]
    opt = torch.optim.AdamW(params, lr=2e-4)
    model.train()
    data = list(examples)
    random.Random(seed).shuffle(data)
    steps = 0
    for ep in range(2):
        for i in range(0, len(data), 8):
            batch = data[i:i + 8]
            texts = [prompt(e["q"]) + e["out"] + tok.eos_token for e in batch]
            plen = [len(tok(prompt(e["q"])).input_ids) for e in batch]
            tok.padding_side = "right"
            x = tok(texts, return_tensors="pt", padding=True)
            tok.padding_side = "left"
            labels = x.input_ids.clone()
            labels[x.attention_mask == 0] = -100
            for j, pl in enumerate(plen):
                labels[j, :pl] = -100
            loss = model(**x, labels=labels).loss
            opt.zero_grad(); loss.backward(); opt.step(); steps += 1
    model.eval()
    with torch.no_grad():                       # merge the adapters back into plain Linear layers
        for parent, nm, w in wrapped:
            w.lin.weight += (w.A @ w.B * w.s).T
            setattr(parent, nm, w.lin)
    return model, steps


def stats(outs):
    return {"mean_chars": float(np.mean([len(o) for o in outs])),
            "with_equation": float(np.mean([bool(re.search(r"\d+\s*[-+*/x×]\s*\d+\s*=", o)) for o in outs]))}


res = {"model": NAME, "rounds": [], "n_train": N_TRAIN, "n_test": N_TEST, "k": K, "examples": train[:3]}
t0 = time.time()
model = AutoModelForCausalLM.from_pretrained(NAME, torch_dtype=torch.float32).eval()
acc, outs = evaluate(model)
res["rounds"].append({"round": 0, "test_acc": acc, **stats(outs)})
print(f"round 0 (base): held-out accuracy {acc * 100:.1f}%  ({time.time() - t0:.0f}s)", flush=True)
collected = []
for r in range(1, ROUNDS + 1):
    qs = [p["q"] for p in train for _ in range(K)]
    samples = generate(model, qs, sample=True)
    good, solved = [], set()
    for i, o in enumerate(samples):
        p = train[i // K]
        if final_number(o) == p["a"]:
            good.append({"q": p["q"], "out": o.strip()}); solved.add(i // K)
    train_acc = len(good) / len(samples)
    with open(f"samples_round{r}.jsonl", "w") as f:
        for i, o in enumerate(samples):
            f.write(json.dumps({"problem": i // K, "out": o, "correct": final_number(o) == train[i // K]["a"]}) + "\n")
    collected += good
    model, steps = finetune(collected, seed=r)
    acc, outs = evaluate(model)
    res["rounds"].append({"round": r, "test_acc": acc, "sample_acc": train_acc, "train_solved": len(solved) / N_TRAIN,
                          "new_examples": len(good), "total_examples": len(collected), "steps": steps, **stats(outs)})
    print(f"round {r}: samples correct {train_acc * 100:.1f}% (problems solved at least once {len(solved) / N_TRAIN * 100:.1f}%), "
          f"{len(collected)} training answers, held-out accuracy {acc * 100:.1f}%  ({time.time() - t0:.0f}s)", flush=True)
    json.dump(res, open("results.json", "w"), indent=1)
accs = [x["test_acc"] for x in res["rounds"]]
res["gains_pp"] = [round((b - a) * 100, 1) for a, b in zip(accs, accs[1:])]
print("per-round gains (points):", res["gains_pp"])
json.dump(res, open("results.json", "w"), indent=1)
