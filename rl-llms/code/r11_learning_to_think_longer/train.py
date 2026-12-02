"""Episode 11: learning to think longer.

Every question ends with "Answer in one short sentence." With that instruction Qwen2.5-0.5B-Instruct answers in about
18 words and is right about 17% of the time (episode 7's data); when it explains step by step it is right about 91%
of the time. GRPO (episode 6) with a checker reward (1 if the last number is right), top 4 layers, 8 questions x 4
answers, 60 steps, answers up to 256 tokens, on episode 7's word problems. Two runs:

    plain     reward = 1 if right else 0
    penalty   reward = (1 if right else 0) - 0.002 per generated token (a length penalty)

Every 10 steps, on 64 held-out problems (greedy): accuracy and length. At the end the trained model is also scored
with output budgets of 16, 32, 64, 128 and 256 tokens.

    python train.py plain       # → run_plain.json
    python train.py penalty     # → run_penalty.json
"""
import json
import os
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from word_problems import correct, problems

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
RM = "../r07_rewards_from_preferences/rm_head.pt"
STEPS, QUESTIONS, GROUP, MAX_NEW, LR, CLIP, TRAIN_LAYERS = 60, 8, 4, 256, 1e-5, 0.2, 4
SHORT = " Answer in one short sentence."
PENALTY = 0.002


class RewardModel:
    def __init__(self, tok):
        self.tok = tok
        self.model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
        ck = torch.load(RM)
        self.head = torch.nn.Linear(self.model.config.hidden_size, 1)
        self.head.load_state_dict(ck["head"])
        self.mu, self.sd = ck["mu"], ck["sd"]

    @torch.no_grad()
    def __call__(self, questions, answers):
        texts = [self.tok.apply_chat_template([{"role": "user", "content": q}, {"role": "assistant", "content": a}],
                                              tokenize=False) for q, a in zip(questions, answers)]
        out = []
        for i in range(0, len(texts), 16):
            enc = self.tok(texts[i:i + 16], return_tensors="pt", padding=True)
            h = self.model(**enc, output_hidden_states=True).hidden_states[-1][:, -1, :]
            out.append(self.head((h - self.mu) / self.sd)[:, 0])
        return torch.cat(out)


def prompt_ids(tok, qs):
    p = [tok.apply_chat_template([{"role": "user", "content": q + SHORT}], add_generation_prompt=True, tokenize=False) for q in qs]
    return tok(p, return_tensors="pt", padding=True)


@torch.no_grad()
def sample(tok, model, qs, n, greedy=False, max_new=None):
    enc = prompt_ids(tok, [q for q in qs for _ in range(n)])
    g = model.generate(**enc, max_new_tokens=max_new or MAX_NEW, do_sample=not greedy, temperature=None if greedy else 0.8,
                       top_p=None, top_k=None, pad_token_id=tok.pad_token_id)
    gen = g[:, enc["input_ids"].shape[1]:]
    return enc, gen, tok.batch_decode(gen, skip_special_tokens=True)


def seq_logps(model, enc, gen, pad_id):
    ids = torch.cat([enc["input_ids"], gen], 1)
    att = torch.cat([enc["attention_mask"], (gen != pad_id).long()], 1)
    logits = model(input_ids=ids, attention_mask=att).logits[:, enc["input_ids"].shape[1] - 1:-1]
    lp = F.log_softmax(logits.float(), -1).gather(-1, gen[..., None])[..., 0]
    return lp, (gen != pad_id).float()


def evaluate(tok, model, rm, test, max_new=None):
    _, gen, texts = sample(tok, model, [q for q, _ in test], 1, greedy=True, max_new=max_new)
    acc = sum(correct(t, a) for t, (_, a) in zip(texts, test)) / len(test)
    tokens = (gen != tok.pad_token_id).sum(1).float().mean().item()
    return {"accuracy": acc, "words": sum(len(t.split()) for t in texts) / len(test), "tokens": tokens, "examples": texts[:4]}


def main(kind, steps=STEPS):
    beta = 0.0
    torch.set_num_threads(int(os.environ.get("THREADS", "16")))
    torch.manual_seed(0)
    rng = random.Random(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32)
    ref = None
    rm = None
    model.requires_grad_(False)
    n = model.config.num_hidden_layers
    train_params = []
    for i in range(n - TRAIN_LAYERS, n):
        for p in model.model.layers[i].parameters():
            p.requires_grad_(True)
            train_params.append(p)
    model.model.norm.weight.requires_grad_(True)
    train_params.append(model.model.norm.weight)
    opt = torch.optim.Adam(train_params, LR)
    train, test = problems(2000, seed=31), problems(64, seed=32)
    log = {"kind": kind, "penalty": PENALTY if kind == "penalty" else 0.0, "lr": LR, "group": GROUP, "questions": QUESTIONS, "trained_params": sum(p.numel() for p in train_params),
           "evals": [], "steps": []}
    model.eval()
    log["evals"].append({"step": 0, **evaluate(tok, model, rm, test)})
    log["budgets_start"] = {b: evaluate(tok, model, rm, test, max_new=b)["accuracy"] for b in (16, 32, 64, 128, 256)}
    print(f"[{kind}] step 0 {log['evals'][-1]}", flush=True)
    t0 = time.time()
    for step in range(1, steps + 1):
        qs = rng.sample(train, QUESTIONS)
        model.eval()
        enc, gen, texts = sample(tok, model, [q for q, _ in qs], GROUP)
        right = torch.tensor([float(correct(t, a)) for t, (_, a) in zip(texts, [x for x in qs for _ in range(GROUP)])])
        n_tok = (gen != tok.pad_token_id).sum(1).float()
        r = right - (PENALTY * n_tok if kind == "penalty" else 0.0)
        g = r.view(QUESTIONS, GROUP)
        adv = ((g - g.mean(1, keepdim=True)) / (g.std(1, keepdim=True) + 1e-4)).view(-1)
        with torch.no_grad():
            old, mask = seq_logps(model, enc, gen, tok.pad_token_id)
            ref_lp = seq_logps(ref, enc, gen, tok.pad_token_id)[0] if ref is not None else None
        model.train()
        lp, _ = seq_logps(model, enc, gen, tok.pad_token_id)
        ratio = torch.exp(lp - old)
        surr = torch.min(ratio * adv[:, None], ratio.clamp(1 - CLIP, 1 + CLIP) * adv[:, None])
        if ref is not None:
            d = ref_lp - lp
            surr = surr - beta * (torch.exp(d) - d - 1)
        loss = -(surr * mask).sum() / mask.sum()
        opt.zero_grad()
        loss.backward()
        opt.step()
        acc = sum(correct(t, a) for t, (q, a) in zip(texts, [x for x in qs for _ in range(GROUP)])) / len(texts)
        words = sum(len(t.split()) for t in texts) / len(texts)
        log["steps"].append({"step": step, "reward": r.mean().item(), "accuracy": acc, "words": words, "tokens": n_tok.mean().item(),
                             "zero_adv_groups": (g.std(1) == 0).float().mean().item()})
        if step % 10 == 0:
            model.eval()
            log["evals"].append({"step": step, **evaluate(tok, model, rm, test)})
            e = log["evals"][-1]
            print(f"[{kind}] step {step}: acc {e['accuracy']:.2f} words {e['words']:.0f} tokens {e['tokens']:.0f} "
                  f"({time.time() - t0:.0f}s) {e['examples'][0][:120]!r}", flush=True)
            json.dump(log, open(f"run_{kind}.json", "w"), indent=1)
    model.eval()
    log["budgets"] = {b: evaluate(tok, model, rm, test, max_new=b)["accuracy"] for b in (16, 32, 64, 128, 256)}
    log["seconds"] = round(time.time() - t0)
    json.dump(log, open(f"run_{kind}.json", "w"), indent=1)
    torch.save({n: p.detach().clone() for n, p in model.named_parameters() if p.requires_grad}, f"final_{kind}.pt")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else STEPS)
