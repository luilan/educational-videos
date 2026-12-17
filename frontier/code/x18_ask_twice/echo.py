"""Ask twice: Echo Distillation (arXiv 2612.10980, 7 Dec 2026) at small scale.

    pip install -r requirements.txt
    python echo.py           # writes results.json (~1 hour on a CPU)

Task (NameIndex-style): a list of 20 first names, then "At which position (1-20) is NAME in the list?". The model
must end with "Answer: N".
1. The frozen model Qwen2.5-0.5B-Instruct answers 300 test lists with the question written once (R1) and with the whole
   user message written twice, separated by a blank line (R2), as in the paper.
2. Echo: the frozen model answers 1,000 training lists under R2; a student (fresh LoRA on the same model) is trained on
   those answers paired with the single-copy prompt. Control: the same, but the teacher answers under R1. No correct
   labels are used anywhere in training. Both students are tested with the single-copy prompt.
"""
import json
import random
import re

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.set_num_threads(8)
NAME = "Qwen/Qwen2.5-0.5B-Instruct"
POOL = ("Ana Ben Carla Dmitri Elena Farid Grace Hugo Ines Jamal Kenji Lena Marco Nadia Omar Priya Quinn Rosa Samir Tara "
        "Umar Vera Wen Xavier Yara Zane Alba Bruno Chloe Diego Emma Felix Gita Hana Ivan Julia Karim Lucia Mateo Nora").split()
tok = AutoTokenizer.from_pretrained(NAME); tok.padding_side = "left"


def item(rng):
    names = rng.sample(POOL, 20)
    k = rng.randrange(20)
    msg = (f"Names: {', '.join(names)}.\nAt which position (1-20) is {names[k]} in the list? "
           f"End with 'Answer: <number>'.")
    return {"msg": msg, "a": k + 1}


def prompt(msg, copies=1):
    user = "\n\n".join([msg] * copies)
    return tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True)


def number(t):
    m = re.findall(r"Answer:\s*(\d+)", t)
    return int(m[-1]) if m else None


def generate(model, prompts, bs=32):
    out = []
    for i in range(0, len(prompts), bs):
        x = tok(prompts[i:i + bs], return_tensors="pt", padding=True)
        with torch.no_grad():
            o = model.generate(**x, max_new_tokens=48, do_sample=False, temperature=None, top_p=None, top_k=None,
                               pad_token_id=tok.eos_token_id)
        out += tok.batch_decode(o[:, x.input_ids.shape[1]:], skip_special_tokens=True)
    return out


def accuracy(outs, items):
    return float(np.mean([number(o) == it["a"] for o, it in zip(outs, items)]))


class LoRA(torch.nn.Module):
    def __init__(self, lin, r=16, alpha=32):
        super().__init__()
        self.lin = lin
        self.A = torch.nn.Parameter(torch.randn(lin.in_features, r) / np.sqrt(lin.in_features))
        self.B = torch.nn.Parameter(torch.zeros(r, lin.out_features))
        self.s = alpha / r

    def forward(self, x):
        return self.lin(x) + (x @ self.A) @ self.B * self.s


def train_student(pairs, seed):
    torch.manual_seed(seed)
    m = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32)
    for p in m.parameters():
        p.requires_grad_(False)
    wrapped = []
    for layer in m.model.layers:
        for parent, names in ((layer.self_attn, ("q_proj", "k_proj", "v_proj", "o_proj")), (layer.mlp, ("up_proj", "down_proj", "gate_proj"))):
            for nm in names:
                w = LoRA(getattr(parent, nm)); setattr(parent, nm, w); wrapped.append((parent, nm, w))
    opt = torch.optim.AdamW([p for _, _, w in wrapped for p in (w.A, w.B)], lr=1e-4)
    m.train()
    data = list(pairs); random.Random(seed).shuffle(data)
    for i in range(0, len(data), 8):
        batch = data[i:i + 8]
        texts = [prompt(e["msg"]) + e["out"] + tok.eos_token for e in batch]
        plen = [len(tok(prompt(e["msg"])).input_ids) for e in batch]
        tok.padding_side = "right"; x = tok(texts, return_tensors="pt", padding=True); tok.padding_side = "left"
        lab = x.input_ids.clone(); lab[x.attention_mask == 0] = -100
        for j, pl in enumerate(plen):
            lab[j, :pl] = -100
        loss = m(**x, labels=lab).loss
        opt.zero_grad(); loss.backward(); opt.step()
    m.eval()
    with torch.no_grad():
        for parent, nm, w in wrapped:
            w.lin.weight += (w.A @ w.B * w.s).T
            setattr(parent, nm, w.lin)
    return m


rng = random.Random(0)
train = [item(rng) for _ in range(1000)]
rng = random.Random(999)
test = [item(rng) for _ in range(300)]
base = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
res = {"model": NAME, "n_train": len(train), "n_test": len(test), "list_len": 20, "example": test[0]["msg"]}
o1 = generate(base, [prompt(t["msg"], 1) for t in test]); o2 = generate(base, [prompt(t["msg"], 2) for t in test])
res["base_once"], res["base_twice"] = accuracy(o1, test), accuracy(o2, test)
print(f"frozen model, question once: {res['base_once'] * 100:.1f}%   written twice: {res['base_twice'] * 100:.1f}%", flush=True)
t1 = generate(base, [prompt(t["msg"], 1) for t in train]); t2 = generate(base, [prompt(t["msg"], 2) for t in train])
res["teacher_train_acc_once"], res["teacher_train_acc_twice"] = accuracy(t1, train), accuracy(t2, train)
print(f"teacher answers on the training lists: once {res['teacher_train_acc_once'] * 100:.1f}%, twice {res['teacher_train_acc_twice'] * 100:.1f}% "
      "(not used for filtering)", flush=True)
del base
for name, outs in (("control", t1), ("echo", t2)):
    st = train_student([{"msg": t["msg"], "out": o.strip()} for t, o in zip(train, outs)], seed=1)
    acc = accuracy(generate(st, [prompt(t["msg"], 1) for t in test]), test)
    res[f"student_{name}"] = acc
    print(f"student trained on the teacher's {'doubled' if name == 'echo' else 'single'}-prompt answers, tested with one copy: {acc * 100:.1f}%", flush=True)
    del st
res["echo_minus_control_pp"] = (res["student_echo"] - res["student_control"]) * 100
print(f"Echo - Control: {res['echo_minus_control_pp']:+.1f} points")
json.dump(res, open("results.json", "w"), indent=1)
