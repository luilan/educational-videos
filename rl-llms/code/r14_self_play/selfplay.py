"""Episode 14: self-play. A proposer picks the problems, a solver learns from them, and the proposer's reward decides
whether the pair climbs or runs away.

Problems: addition with 1 to 4 digits per number, "4071+386=" → "4457." (16 difficulty levels: digits of a × digits of
b). The solver is tiny_gpt (episodes 1-6, context 16), pre-trained only on numbers with up to 2 digits (3,000 worked
examples), so 3- and 4-digit sums are new to it. The proposer is a policy over the 16 levels (a softmax, trained with
REINFORCE). Every round: the proposer picks 64 problems; the solver answers each 8 times (temperature 1); the solver is
trained with GRPO on its own answers (checker reward); the proposer is rewarded by one of these rules, with r̄ = the
solver's success rate on the problem:
  uniform        no proposer: every level equally often (a fixed curriculum-free baseline)
  adversarial    1 − r̄                              (pick what the solver fails at)
  absolute zero  1 − r̄ if r̄ > 0, else 0             (Absolute Zero, Zhao et al., arXiv 2505.03335: unsolvable tasks earn 0)
  learnability   r̄ (1 − r̄)                          (highest where the solver is right half the time)
Every 100 rounds the solver is tested greedily on 50 fresh problems per level.

    python selfplay.py 3                 # ~7 min per rule on a CPU → base.pt, run_<rule>.json
    python selfplay.py 3 "" 150          # pre-training adds 150 three-digit examples → base_n3_150.pt, run_<rule>_n3_150.json
"""
import json
import math
import random
import sys
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

CHARS = "0123456789+=."
STOI = {c: i for i, c in enumerate(CHARS)}
VOCAB, END = len(CHARS), STOI["."]
BLOCK, MAX_ANS = 16, 6
LEVELS = [(da, db) for da in range(1, 5) for db in range(1, 5)]
ROUNDS, PROBLEMS, GROUP, LR, P_LR = 2000, 64, 8, 3e-4, 0.05


def enc(s):
    return [STOI[c] for c in s]


def dec(ids):
    return "".join(CHARS[i] for i in ids)


def number(rng, digits):
    return rng.randint(10 ** (digits - 1) if digits > 1 else 0, 10 ** digits - 1)


class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, heads, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
        self.register_buffer("mask", torch.triu(torch.ones(BLOCK, BLOCK, dtype=torch.bool), 1))

    def forward(self, x):
        T = x.shape[1]
        h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=self.mask[:T, :T], need_weights=False)[0]
        return x + self.mlp(self.ln2(x))


class TinyGPT(nn.Module):
    def __init__(self, d=64, heads=4, layers=2):
        super().__init__()
        self.tok, self.pos = nn.Embedding(VOCAB, d), nn.Embedding(BLOCK, d)
        self.blocks = nn.Sequential(*[Block(d, heads) for _ in range(layers)])
        self.ln, self.head = nn.LayerNorm(d), nn.Linear(d, VOCAB)

    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.shape[1]))
        return self.head(self.ln(self.blocks(x)))


def pretrain(seed=0, n=3000, steps=3000, n3=0):
    """n worked examples with up to 2 digits per number, plus n3 with a 3-digit number (a few stepping stones)."""
    torch.manual_seed(seed)
    rng = random.Random(seed)
    data = []
    for _ in range(n):
        a, b = number(rng, rng.randint(1, 2)), number(rng, rng.randint(1, 2))
        data.append((f"{a}+{b}=", f"{a + b}."))
    for _ in range(n3):
        da, db = rng.choice([(3, 1), (3, 2), (3, 3), (1, 3), (2, 3)])
        a, b = number(rng, da), number(rng, db)
        data.append((f"{a}+{b}=", f"{a + b}."))
    n = len(data)
    model = TinyGPT()
    opt = torch.optim.Adam(model.parameters(), 1e-3)
    for _ in range(steps):
        batch = [data[rng.randrange(n)] for _ in range(64)]
        L = max(len(p) + len(x) for p, x in batch)
        idx, m = torch.full((64, L), END), torch.zeros(64, L, dtype=torch.bool)
        for j, (p, x) in enumerate(batch):
            ids = enc(p + x)
            idx[j, :len(ids)] = torch.tensor(ids)
            m[j, len(p):len(ids)] = True
        loss = F.cross_entropy(model(idx[:, :-1]).reshape(-1, VOCAB), idx[:, 1:].reshape(-1), reduction="none").view(64, L - 1)
        loss = (loss * m[:, 1:]).sum() / m[:, 1:].sum()
        opt.zero_grad(); loss.backward(); opt.step()
    return model


@torch.no_grad()
def answer(model, probs, n=1, greedy=False, gen=None):
    """probs: list of (a, b). Returns rows (prompt+answer ids), prompt lengths, answer strings, rewards."""
    qs = [p for p in probs for _ in range(n)]
    prompts = [enc(f"{a}+{b}=") for a, b in qs]
    rows = [list(p) for p in prompts]
    done = [False] * len(rows)
    for _ in range(MAX_ANS):
        L = max(len(r) for r in rows)
        idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
        logits = model(idx)[torch.arange(len(rows)), torch.tensor([len(r) - 1 for r in rows])]
        nxt = logits.argmax(-1) if greedy else torch.multinomial(F.softmax(logits, -1), 1, generator=gen)[:, 0]
        for j, t in enumerate(nxt.tolist()):
            if not done[j]:
                rows[j].append(t)
                done[j] = t == END or len(rows[j]) >= BLOCK
        if all(done):
            break
    ans = [dec(r[len(p):]) for r, p in zip(rows, prompts)]
    rew = [1.0 if s == f"{a + b}." else 0.0 for (a, b), s in zip(qs, ans)]
    return rows, [len(p) for p in prompts], ans, rew


def logprob(model, rows, plens):
    L = max(len(r) for r in rows)
    idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
    pos = torch.arange(L - 1)[None]
    lens = torch.tensor([len(r) for r in rows])[:, None]
    m = (pos >= torch.tensor(plens)[:, None] - 1) & (pos < lens - 1)
    lp = F.log_softmax(model(idx[:, :-1]), -1).gather(-1, idx[:, 1:, None])[..., 0]
    return (lp * m).sum(-1)


def test(model, seed=7, per=50):
    rng = random.Random(seed)
    acc = {}
    for da, db in LEVELS:
        probs = [(number(rng, da), number(rng, db)) for _ in range(per)]
        acc[f"{da}x{db}"] = sum(answer(model, probs, greedy=True)[3]) / per
    return acc


def proposer_reward(rule, rbar):
    if rule == "adversarial":
        return 1 - rbar
    if rule == "absolute zero":
        return 0.0 if rbar == 0 else 1 - rbar
    if rule == "learnability":
        return rbar * (1 - rbar)
    return 0.0


def run(rule, base_state, seed=1):
    torch.manual_seed(seed)
    rng, gen = random.Random(seed), torch.Generator().manual_seed(seed)
    model = TinyGPT()
    model.load_state_dict(base_state)
    opt = torch.optim.Adam(model.parameters(), LR)
    logits = torch.zeros(len(LEVELS), requires_grad=True)
    popt = torch.optim.Adam([logits], P_LR)
    log = {"rule": rule, "rounds": [], "tests": []}
    t0 = time.time()
    for rnd in range(ROUNDS + 1):
        if rnd % 100 == 0:
            acc = test(model.eval())
            dist = F.softmax(logits, 0).tolist() if rule != "uniform" else [1 / len(LEVELS)] * len(LEVELS)
            log["tests"].append({"round": rnd, "accuracy": acc, "mean": sum(acc.values()) / len(acc), "proposer": dist})
            top = max(range(len(LEVELS)), key=lambda i: dist[i])
            print(f"[{rule}] round {rnd}: mean {log['tests'][-1]['mean']:.3f} 4x4 {acc['4x4']:.2f} 3x3 {acc['3x3']:.2f} "
                  f"proposer top {LEVELS[top]} {dist[top]:.2f} ({time.time() - t0:.0f}s)", flush=True)
        if rnd == ROUNDS:
            break
        if rule == "uniform":
            arms = [rng.randrange(len(LEVELS)) for _ in range(PROBLEMS)]
        else:
            arms = torch.multinomial(F.softmax(logits.detach(), 0), PROBLEMS, replacement=True, generator=gen).tolist()
        probs = [(number(rng, LEVELS[i][0]), number(rng, LEVELS[i][1])) for i in arms]
        rows, plens, ans, rew = answer(model.eval(), probs, n=GROUP, gen=gen)
        r = torch.tensor(rew).view(PROBLEMS, GROUP)
        rbar = r.mean(1)
        adv = (r - rbar[:, None]).flatten()
        model.train()
        loss = -(adv * logprob(model, rows, plens)).mean()
        opt.zero_grad(); loss.backward(); opt.step()
        pr = torch.tensor([proposer_reward(rule, x) for x in rbar.tolist()])
        if rule != "uniform":
            lp = F.log_softmax(logits, 0)[torch.tensor(arms)]
            ploss = -((pr - pr.mean()) * lp).mean()
            popt.zero_grad(); ploss.backward(); popt.step()
        log["rounds"].append({"round": rnd, "solve_rate": rbar.mean().item(), "proposer_reward": pr.mean().item(),
                              "zero_signal": int(((r == r[:, :1]).all(1)).sum()),
                              "mean_digits": sum(LEVELS[i][0] + LEVELS[i][1] for i in arms) / len(arms)})
    return log


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    rules = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else ["uniform", "adversarial", "absolute zero", "learnability"]
    n3 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    tag = f"_n3_{n3}" if n3 else ""
    try:
        base = TinyGPT(); base.load_state_dict(torch.load(f"base{tag}.pt"))
    except FileNotFoundError:
        base = pretrain(n3=n3); torch.save(base.state_dict(), f"base{tag}.pt")
    print("base", {k: round(v, 2) for k, v in test(base.eval()).items()}, flush=True)
    for rule in rules:
        log = run(rule, base.state_dict())
        json.dump(log, open(f"run_{rule.replace(' ', '_')}{tag}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
