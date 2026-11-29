"""Episode 9: verifiable rewards.

GRPO (episode 6) on Qwen2.5-0.5B-Instruct on harder three-step word problems (two 2-digit multiplications), with
one of two rewards and the same budget:

    checker   1 if the last number in the answer is the right result, else 0 (a program: verifiable)
    rm        episode 7's reward model (learned from preferences on easier problems)

Only the last 4 transformer layers and the final norm are trained. Every 10 steps, on 64 held-out problems
(greedy): accuracy (checked by the program), the reward model's score, and length.

    python train.py checker     # → run_checker.json
    python train.py rm          # → run_rm.json
"""
import json
import os
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from hard_problems import correct, problems

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
RM = "../r07_rewards_from_preferences/rm_head.pt"
STEPS, QUESTIONS, GROUP, MAX_NEW, LR, CLIP, TRAIN_LAYERS = 60, 8, 4, 320, 1e-5, 0.2, 4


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
    p = [tok.apply_chat_template([{"role": "user", "content": q}], add_generation_prompt=True, tokenize=False) for q in qs]
    return tok(p, return_tensors="pt", padding=True)


@torch.no_grad()
def sample(tok, model, qs, n, greedy=False):
    enc = prompt_ids(tok, [q for q in qs for _ in range(n)])
    g = model.generate(**enc, max_new_tokens=MAX_NEW, do_sample=not greedy, temperature=None if greedy else 0.8,
                       top_p=None, top_k=None, pad_token_id=tok.pad_token_id)
    gen = g[:, enc["input_ids"].shape[1]:]
    return enc, gen, tok.batch_decode(gen, skip_special_tokens=True)


def seq_logps(model, enc, gen, pad_id):
    ids = torch.cat([enc["input_ids"], gen], 1)
    att = torch.cat([enc["attention_mask"], (gen != pad_id).long()], 1)
    logits = model(input_ids=ids, attention_mask=att).logits[:, enc["input_ids"].shape[1] - 1:-1]
    lp = F.log_softmax(logits.float(), -1).gather(-1, gen[..., None])[..., 0]
    return lp, (gen != pad_id).float()


def evaluate(tok, model, rm, test):
    _, _, texts = sample(tok, model, [q for q, _ in test], 1, greedy=True)
    r = rm([q for q, _ in test], texts)
    acc = sum(correct(t, a) for t, (_, a) in zip(texts, test)) / len(test)
    words = sum(len(t.split()) for t in texts) / len(test)
    return {"rm": r.mean().item(), "accuracy": acc, "words": words, "examples": texts[:4]}


def main(reward_kind, steps=STEPS):
    beta = 0.0
    torch.set_num_threads(int(os.environ.get("THREADS", "16")))
    torch.manual_seed(0)
    rng = random.Random(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32)
    ref = None
    rm = RewardModel(tok)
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
    train, test = problems(2000, seed=21), problems(64, seed=22)
    log = {"reward": reward_kind, "lr": LR, "group": GROUP, "questions": QUESTIONS, "trained_params": sum(p.numel() for p in train_params),
           "evals": [], "steps": []}
    model.eval()
    log["evals"].append({"step": 0, **evaluate(tok, model, rm, test)})
    print(f"[{reward_kind}] step 0 {log['evals'][-1]}", flush=True)
    t0 = time.time()
    for step in range(1, steps + 1):
        qs = rng.sample(train, QUESTIONS)
        model.eval()
        enc, gen, texts = sample(tok, model, [q for q, _ in qs], GROUP)
        answers = [a for _, a in qs for _ in range(GROUP)]
        rm_scores = rm([q for q, _ in qs for _ in range(GROUP)], texts)
        r = torch.tensor([float(correct(t, a)) for t, a in zip(texts, answers)]) if reward_kind == "checker" else rm_scores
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
        log["steps"].append({"step": step, "rm": rm_scores.mean().item(), "accuracy": acc, "words": words,
                             "zero_adv_groups": (g.std(1) == 0).float().mean().item()})
        if step % 10 == 0:
            model.eval()
            log["evals"].append({"step": step, **evaluate(tok, model, rm, test)})
            e = log["evals"][-1]
            print(f"[{reward_kind}] step {step}: rm {e['rm']:+.2f} acc {e['accuracy']:.2f} words {e['words']:.0f} "
                  f"({time.time() - t0:.0f}s) {e['examples'][0][:120]!r}", flush=True)
            json.dump(log, open(f"run_{reward_kind}.json", "w"), indent=1)
    log["seconds"] = round(time.time() - t0)
    json.dump(log, open(f"run_{reward_kind}.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else STEPS)
