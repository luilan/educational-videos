"""Episode 14: memory in the weights. Teach new facts by fine-tuning, and measure what it destroys.

The facts are episode 10's unit rules ("1 glorp = 5 glorbs", 9 rules), taught to Qwen2.5-0.5B-Instruct as questions
with no context ("How many glorbs is 1 glorp?" → "5"). Phase 1 teaches all 9; phase 2 teaches the 3 rules that change
(new numbers only, as a stream would). Each method trains until it answers every taught question right (checked every
5 steps, at most 150 steps), so they are compared at the same level of learning. Measured after each phase:
  taught       the taught questions (current numbers)
  paraphrase   the same facts asked another way ("1 glorp is how many glorbs?")
  use          the facts used in a question ("How many glorbs is 3 glorps?")
  kept         phase-1 facts that did not change, after phase 2
  old knowledge  questions the original model answered right before training (capitals, times tables)
Methods:
  full     all weights, Adam, lr 1e-5
  lora     rank-8 adapters on every attention and MLP projection (written here, no peft), lr 1e-3
  sparse   only the MLP neurons the new facts use most relative to background text (activation on the facts divided by
           activation on background text, top 1,000 of 116,736 neurons, chosen again for each phase); their input and
           output weights are trained, lr 1e-4. A stand-in for sparse memory finetuning (Lin et al., arXiv
           2510.15103), which selects slots of a dedicated memory layer the same way (TF-IDF); Qwen has no memory
           layer, so MLP neurons play the slots.

    python weights.py [threads] [method,...]     # a few minutes per method on a CPU → results_<method>.json
    python sweep.py                              # 3 learning rates per method → results_<method>_lr<lr>.json, sweep.json
"""
import json
import math
import re
import sys
import time

import torch
import torch.nn as nn
from transformers import AutoModelForCausalLM, AutoTokenizer

from memory_bench import UNITS, world

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
SYSTEM = "Answer with just the answer."
CAPITALS = [("France", "Paris"), ("Germany", "Berlin"), ("Italy", "Rome"), ("Spain", "Madrid"), ("Japan", "Tokyo"),
            ("China", "Beijing"), ("Russia", "Moscow"), ("Egypt", "Cairo"), ("Canada", "Ottawa"), ("Australia", "Canberra"),
            ("Brazil", "Brasília"), ("Argentina", "Buenos Aires"), ("Mexico", "Mexico City"), ("India", "New Delhi"),
            ("Kenya", "Nairobi"), ("Greece", "Athens"), ("Portugal", "Lisbon"), ("Sweden", "Stockholm"),
            ("Norway", "Oslo"), ("Finland", "Helsinki"), ("Poland", "Warsaw"), ("Austria", "Vienna"),
            ("Ireland", "Dublin"), ("Peru", "Lima"), ("Chile", "Santiago"), ("Turkey", "Ankara"), ("Iran", "Tehran"),
            ("Thailand", "Bangkok"), ("Vietnam", "Hanoi"), ("South Korea", "Seoul"), ("Indonesia", "Jakarta"),
            ("Cuba", "Havana"), ("Hungary", "Budapest"), ("Denmark", "Copenhagen"), ("Belgium", "Brussels"),
            ("Netherlands", "Amsterdam"), ("Switzerland", "Bern"), ("Colombia", "Bogotá"), ("Nigeria", "Abuja"),
            ("Morocco", "Rabat")]
BACKGROUND = [
    "The weather was mild for most of the week, with a little rain on Thursday.",
    "She opened the window and listened to the traffic in the street below.",
    "The committee will publish its report at the end of the month.",
    "Most rivers in the region flow north towards the sea.",
    "He forgot his umbrella on the train again.",
    "The museum is closed on Mondays and on public holidays.",
    "A good recipe lists the ingredients in the order they are used.",
    "The library added a new reading room on the second floor.",
    "Prices rose slightly in the spring and fell again in the autumn.",
    "The children played football in the park until it got dark.",
    "Our team meets every Tuesday to plan the next release.",
    "The bridge was built in the nineteenth century and repaired twice since.",
]


def old_questions():
    qs = [(f"What is the capital of {c}?", a) for c, a in CAPITALS]
    qs += [(f"What is {a} times {b}?", str(a * b)) for a in range(3, 13) for b in range(a, 13)]
    return qs


def fact_sets(phase, rates, new_rates, changed):
    """Taught questions (phase 1: all rules; phase 2: changed rules at their new number) and the test sets."""
    cur = rates if phase == 1 else new_rates
    idx = range(len(rates)) if phase == 1 else changed
    taught = [(f"How many {UNITS[i + 1]}s is 1 {UNITS[i]}?", str(cur[i])) for i in idx]
    allr = range(len(rates))
    test = {"taught": [(f"How many {UNITS[i + 1]}s is 1 {UNITS[i]}?", str(cur[i])) for i in allr],
            "paraphrase": [(f"1 {UNITS[i]} is how many {UNITS[i + 1]}s?", str(cur[i])) for i in allr],
            "use": [(f"How many {UNITS[i + 1]}s is 3 {UNITS[i]}s?", str(3 * cur[i])) for i in allr]}
    return taught, test


class LoRA(nn.Module):
    def __init__(self, base, r=8, alpha=16):
        super().__init__()
        self.base, self.scale = base, alpha / r
        self.A = nn.Parameter(torch.randn(r, base.in_features) / math.sqrt(base.in_features))
        self.B = nn.Parameter(torch.zeros(base.out_features, r))

    def forward(self, x):
        return self.base(x) + (x @ self.A.T @ self.B.T) * self.scale


def add_lora(model):
    for layer in model.model.layers:
        for mod, names in ((layer.self_attn, ("q_proj", "k_proj", "v_proj", "o_proj")), (layer.mlp, ("gate_proj", "up_proj", "down_proj"))):
            for n in names:
                setattr(mod, n, LoRA(getattr(mod, n)))


def chat(tok, q):
    return tok.apply_chat_template([{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}],
                                   add_generation_prompt=True, tokenize=False)


@torch.no_grad()
def ask(tok, model, qs):
    tok.padding_side = "left"
    out = []
    for i in range(0, len(qs), 20):
        batch = qs[i:i + 20]
        enc = tok([chat(tok, q) for q, _ in batch], return_tensors="pt", padding=True)
        g = model.generate(**enc, max_new_tokens=10, do_sample=False, pad_token_id=tok.pad_token_id)
        texts = tok.batch_decode(g[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        for (q, a), t in zip(batch, texts):
            out.append(a.lower() in t.lower() if not a.isdigit() else (re.findall(r"\d+", t)[:1] == [a]))
    return out


def batch_for(tok, taught):
    tok.padding_side = "right"
    texts = [chat(tok, q) + a + tok.eos_token for q, a in taught]
    enc = tok(texts, return_tensors="pt", padding=True)
    labels = enc["input_ids"].clone()
    for j, (q, a) in enumerate(taught):
        n_prompt = len(tok(chat(tok, q))["input_ids"])
        labels[j, :n_prompt] = -100
    labels[enc["attention_mask"] == 0] = -100
    return enc, labels


@torch.no_grad()
def neuron_scores(tok, model, texts):
    """Mean |activation| of every MLP neuron (input of down_proj) over the tokens of the texts: [layers, 4864]."""
    acts = []
    hooks = [l.mlp.down_proj.register_forward_hook(lambda m, i, o: acts.append(i[0].abs().mean((0, 1))))
             for l in model.model.layers]
    tok.padding_side = "right"
    for t in texts:
        acts_before = len(acts)
        model(**tok(t, return_tensors="pt"))
    for h in hooks:
        h.remove()
    L = len(model.model.layers)
    a = torch.stack(acts).view(len(texts), L, -1)
    return a.mean(0)


def sparse_masks(tok, model, taught, top=1000):
    facts = [chat(tok, q) + a for q, a in taught]
    f = neuron_scores(tok, model, facts)
    b = neuron_scores(tok, model, BACKGROUND)
    score = f / (b + 1e-3)
    flat = torch.topk(score.flatten(), top).indices
    mask = torch.zeros_like(score, dtype=torch.bool).flatten()
    mask[flat] = True
    return mask.view_as(score)


LR = {"full": 1e-5, "lora": 1e-3, "sparse": 1e-4}


def train(tok, model, method, taught, max_steps=150, check_every=5, mask=None, lr=None):
    if method == "full":
        params = [p for p in model.parameters()]
    elif method == "lora":
        params = [p for n, p in model.named_parameters() if n.endswith(".A") or n.endswith(".B")]
    else:
        params = []
        for l, layer in enumerate(model.model.layers):
            m = mask[l]
            for w, dim in ((layer.mlp.down_proj.weight, 1), (layer.mlp.up_proj.weight, 0), (layer.mlp.gate_proj.weight, 0)):
                w.requires_grad_(True)
                keep = m.view(1, -1) if dim == 1 else m.view(-1, 1)
                w.register_hook(lambda g, keep=keep: g * keep)
                params.append(w)
    opt = torch.optim.Adam(params, lr=lr or LR[method])
    enc, labels = batch_for(tok, taught)
    model.train()
    steps, losses = 0, []
    for steps in range(1, max_steps + 1):
        loss = model(**enc, labels=labels).loss
        opt.zero_grad()
        loss.backward()
        opt.step()
        losses.append(loss.item())
        if steps % check_every == 0:
            model.eval()
            ok = all(ask(tok, model, taught))
            model.train()
            if ok:
                break
    model.eval()
    return steps, losses


def run(method, threads, lr=None, tag=""):
    torch.manual_seed(0)
    torch.set_num_threads(threads)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    rates, new_rates, changed = world()
    old = old_questions()
    base_ok = ask(tok, model, old)
    old = [q for q, ok in zip(old, base_ok) if ok]
    print(f"old knowledge: {len(old)} questions the original model answers right", flush=True)
    if method == "lora":
        add_lora(model)
        for n, p in model.named_parameters():
            p.requires_grad_(n.endswith(".A") or n.endswith(".B"))
    elif method == "sparse":
        for p in model.parameters():
            p.requires_grad_(False)
    out = {"method": method, "lr": lr or LR[method], "old_questions": len(old), "rates": rates, "new_rates": new_rates, "changed": changed, "phases": []}
    for phase in (1, 2):
        taught, test = fact_sets(phase, rates, new_rates, changed)
        mask = sparse_masks(tok, model, taught) if method == "sparse" else None
        t0 = time.time()
        steps, losses = train(tok, model, method, taught, mask=mask, lr=lr)
        res = {"phase": phase, "steps": steps, "seconds": round(time.time() - t0), "loss_first": losses[0], "loss_last": losses[-1],
               "old_knowledge": sum(ask(tok, model, old)) / len(old)}
        for k, qs in test.items():
            ok = ask(tok, model, qs)
            res[k] = sum(ok) / len(ok)
            if phase == 2:
                res[k + "_changed"] = sum(ok[i] for i in changed) / len(changed)
                res[k + "_unchanged"] = sum(ok[i] for i in range(len(ok)) if i not in changed) / (len(ok) - len(changed))
        if mask is not None:
            res["neurons_per_layer"] = mask.sum(1).tolist()
        out["phases"].append(res)
        print(method, lr or LR[method], json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items() if k != "neurons_per_layer"}), flush=True)
        json.dump(out, open(f"results_{method}{tag}.json", "w"), indent=1)


if __name__ == "__main__":
    th = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for m in (sys.argv[2].split(",") if len(sys.argv) > 2 else ("full", "lora", "sparse")):
        run(m, th)
