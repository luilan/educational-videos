"""Episode 13: RL for agents. A tiny model learns, by reward alone, to use a calculator tool across several turns.

Task: three two-digit numbers, "47+38+12=". The model writes characters one at a time. If it writes a call such as
"47+38?", the environment runs the tool and appends the result and a separator, "85;" (an observation: the model did
not write it, so it is excluded from the loss). The episode ends with an answer followed by "." (or after 30
characters). Reward: 1 if the final answer is a+b+c, else 0: only at the end of the whole episode.

    47+38+12=47+38?85;85+12?97;97.        a good episode: two tool calls, then the answer

The base model (tiny_gpt as in episodes 1-6, with a longer context and the two extra characters "?" and ";") is
pre-trained on 3,000 direct examples ("47+38+12=97.") and only 60 tool-use demonstrations, so it rarely calls the
tool. Then GRPO on whole episodes (episode 6): 32 questions × 8 episodes per step, advantage = reward − group mean,
every character the model wrote in the episode gets that advantage.
Runs: "tools" (the tool works) and "no tools" ("?" is never sampled), same budget.

    python agent_rl.py 4          # 60 demonstrations: ~10 min → base.pt, run_tools.json, run_no_tools.json
    python agent_rl.py 4 300      # 300 demonstrations: → base_demos300.pt, run_tools_demos300.json
"""
import json
import random
import re
import sys
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

CHARS = "0123456789+=.?;"
STOI = {c: i for i, c in enumerate(CHARS)}
VOCAB, END, CALL, SEP = len(CHARS), STOI["."], STOI["?"], STOI[";"]
MAX_GEN, BLOCK = 30, 40
N_DIRECT, N_TOOL, PRE_STEPS = 3000, 60, 3000
STEPS, QUESTIONS, GROUP, LR = 600, 32, 8, 3e-4


def enc(s):
    return [STOI[c] for c in s]


def dec(ids):
    return "".join(CHARS[i] for i in ids)


def questions(seed, n):
    rng = random.Random(seed)
    return [(rng.randint(10, 99), rng.randint(10, 99), rng.randint(10, 99)) for _ in range(n)]


def prompt(q):
    return f"{q[0]}+{q[1]}+{q[2]}="


def tool_trace(q):
    a, b, c = q
    return f"{a}+{b}?{a + b};{a + b}+{c}?{a + b + c};{a + b + c}."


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


def pretrain(n_tool=N_TOOL, seed=0):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    qs = questions(100, N_DIRECT + n_tool)
    texts = [(prompt(q), f"{sum(q)}.") for q in qs[:N_DIRECT]] + [(prompt(q), tool_trace(q)) for q in qs[N_DIRECT:]]
    model = TinyGPT()
    opt = torch.optim.Adam(model.parameters(), 1e-3)
    for step in range(PRE_STEPS):
        batch = [texts[rng.randrange(len(texts))] for _ in range(64)]
        L = max(len(p) + len(a) for p, a in batch)
        idx = torch.full((64, L), END)
        tgt_mask = torch.zeros(64, L, dtype=torch.bool)
        for j, (p, a) in enumerate(batch):
            ids = enc(p + a)
            idx[j, :len(ids)] = torch.tensor(ids)
            tgt_mask[j, len(p):len(ids)] = True
        logits = model(idx[:, :-1])
        loss = F.cross_entropy(logits.reshape(-1, VOCAB), idx[:, 1:].reshape(-1), reduction="none").view(64, L - 1)
        loss = (loss * tgt_mask[:, 1:]).sum() / tgt_mask[:, 1:].sum()
        opt.zero_grad(); loss.backward(); opt.step()
    return model


def tool(call):
    m = re.fullmatch(r"(\d+)\+(\d+)", call)
    return str(int(m.group(1)) + int(m.group(2))) if m else ""


@torch.no_grad()
def rollout(model, qs, tools=True, greedy=False, gen=None):
    """Play one episode per question. Returns token rows, a mask of model-written positions, rewards, texts, calls."""
    B = len(qs)
    rows = [enc(prompt(q)) for q in qs]
    written = [[False] * len(r) for r in rows]
    done = [False] * B
    calls = [0] * B
    for _ in range(MAX_GEN):
        if all(done):
            break
        L = max(len(r) for r in rows)
        idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
        logits = model(idx)[torch.arange(B), torch.tensor([len(r) - 1 for r in rows])]
        if not tools:
            logits[:, CALL] = -1e9
        nxt = logits.argmax(-1) if greedy else torch.multinomial(F.softmax(logits, -1), 1, generator=gen)[:, 0]
        for j in range(B):
            if done[j]:
                continue
            t = nxt[j].item()
            rows[j].append(t); written[j].append(True)
            text = dec(rows[j])
            if t == END or len(rows[j]) >= BLOCK - 6:
                done[j] = True
            elif t == CALL:
                calls[j] += 1
                last = max(text.rfind("="), text.rfind(";"))
                obs = enc(tool(text[last + 1:-1]) + ";")
                rows[j] += obs; written[j] += [False] * len(obs)
                if len(rows[j]) >= BLOCK - 6:
                    done[j] = True
    texts = [dec(r) for r in rows]
    rewards = []
    for q, s in zip(qs, texts):
        tail = s[max(s.rfind("="), s.rfind(";")) + 1:]
        rewards.append(1.0 if tail == f"{sum(q)}." else 0.0)
    return rows, written, rewards, texts, calls


def logprob(model, rows, written):
    L = max(len(r) for r in rows)
    idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
    m = torch.tensor([w + [False] * (L - len(w)) for w in written])
    lp = F.log_softmax(model(idx[:, :-1]), -1).gather(-1, idx[:, 1:, None])[..., 0]
    return (lp * m[:, 1:]).sum(-1)


def evaluate(model, test, tools):
    rows, written, rewards, texts, calls = rollout(model, test, tools=tools, greedy=True)
    return {"accuracy": sum(rewards) / len(rewards), "calls_per_episode": sum(calls) / len(calls),
            "uses_tool": sum(c > 0 for c in calls) / len(calls), "examples": texts[:4]}


def train(base_state, tools, seed=1):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    gen = torch.Generator().manual_seed(seed)
    model = TinyGPT()
    model.load_state_dict(base_state)
    opt = torch.optim.Adam(model.parameters(), LR)
    train_qs, test = questions(1, 5000), questions(2, 500)
    log = {"tools": tools, "steps": [], "evals": []}
    t0 = time.time()
    for step in range(STEPS + 1):
        if step % 50 == 0:
            e = evaluate(model.eval(), test, tools)
            e["step"] = step
            log["evals"].append(e)
            print(f"[{'tools' if tools else 'no tools'}] step {step}: acc {e['accuracy']:.3f} calls {e['calls_per_episode']:.2f} "
                  f"{e['examples'][0]} ({time.time() - t0:.0f}s)", flush=True)
        if step == STEPS:
            break
        qs = [q for q in rng.sample(train_qs, QUESTIONS) for _ in range(GROUP)]
        rows, written, rewards, texts, calls = rollout(model.eval(), qs, tools=tools, gen=gen)
        r = torch.tensor(rewards).view(QUESTIONS, GROUP)
        adv = (r - r.mean(1, keepdim=True)).flatten()
        model.train()
        loss = -(adv * logprob(model, rows, written)).mean()
        opt.zero_grad(); loss.backward(); opt.step()
        log["steps"].append({"step": step, "reward": r.mean().item(), "calls": sum(calls) / len(calls),
                             "zero_adv_groups": int(((r == r[:, :1]).all(1)).sum()),
                             "reward_with_calls": sum(x for x, c in zip(rewards, calls) if c) / max(1, sum(c > 0 for c in calls)),
                             "episodes_with_calls": sum(c > 0 for c in calls) / len(calls)})
    return model, log


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    n_tool = int(sys.argv[2]) if len(sys.argv) > 2 else N_TOOL
    tag = "" if n_tool == N_TOOL else f"_demos{n_tool}"
    t0 = time.time()
    base = pretrain(n_tool)
    torch.save(base.state_dict(), f"base{tag}.pt")
    test = questions(2, 500)
    b = {"with tool": evaluate(base.eval(), test, True), "tool disabled": evaluate(base.eval(), test, False)}
    print("base", json.dumps({k: {kk: v[kk] for kk in ("accuracy", "calls_per_episode")} for k, v in b.items()}), f"{time.time() - t0:.0f}s", flush=True)
    json.dump(b, open(f"base_eval{tag}.json", "w"), indent=1)
    for tools in ((True,) if tag else (True, False)):
        _, log = train(base.state_dict(), tools)
        json.dump(log, open(f"run_{'tools' if tools else 'no_tools'}{tag}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
