"""The model read throughout Interpretability, Hands-On: tiny_gpt (2 layers, 64 dimensions, 4 heads per layer) trained
to add two-digit numbers, "47+38=" → "85.". Every character is a token. Copy this file into each episode's code folder.

Same architecture as Reinforcement Learning for LLMs (episodes 1-6), but trained with full supervision on 7,100 sums
until it is almost always right, so there is a clean behaviour to explain. The forward pass can record everything:
the residual stream before and after each layer, every head's attention weights, every MLP neuron.

    python adder.py      # ~5 min on a CPU → adder.pt
"""
import random
import sys

import torch
import torch.nn as nn
import torch.nn.functional as F

CHARS = "0123456789+=."
STOI = {c: i for i, c in enumerate(CHARS)}
VOCAB, END = len(CHARS), STOI["."]
Q_LEN, MAX_ANS = 6, 4
BLOCK = Q_LEN + MAX_ANS
D, HEADS, LAYERS = 64, 4, 2


def encode(s):
    return [STOI[c] for c in s]


def decode(ids):
    return "".join(CHARS[i] for i in ids)


def split(seed=0, n_test=1000):
    qs = [(a, b) for a in range(10, 100) for b in range(10, 100)]
    random.Random(seed).shuffle(qs)
    return qs[n_test:], qs[:n_test]


def text(a, b):
    return f"{a}+{b}={a + b}."


class Block(nn.Module):
    """Pre-norm transformer block with explicit attention so every head's weights and every neuron can be read."""
    def __init__(self):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(D), nn.LayerNorm(D)
        self.qkv = nn.Linear(D, 3 * D)
        self.proj = nn.Linear(D, D)
        self.fc, self.out = nn.Linear(D, 4 * D), nn.Linear(4 * D, D)
        self.register_buffer("mask", torch.triu(torch.ones(BLOCK, BLOCK, dtype=torch.bool), 1))

    def forward(self, x, rec=None, name=""):
        B, T, _ = x.shape
        q, k, v = self.qkv(self.ln1(x)).view(B, T, 3, HEADS, D // HEADS).permute(2, 0, 3, 1, 4)
        att = (q @ k.transpose(-1, -2)) / (D // HEADS) ** 0.5
        att = att.masked_fill(self.mask[:T, :T], float("-inf")).softmax(-1)          # [B, heads, T, T]
        heads = att @ v                                                                # [B, heads, T, d_head]
        attn_out = self.proj(heads.transpose(1, 2).reshape(B, T, D))
        x = x + attn_out
        neurons = F.gelu(self.fc(self.ln2(x)))                                         # [B, T, 256]
        mlp_out = self.out(neurons)
        if rec is not None:
            rec[f"{name}.attn"], rec[f"{name}.attn_out"] = att, attn_out
            rec[f"{name}.neurons"], rec[f"{name}.mlp_out"] = neurons, mlp_out
        return x + mlp_out


class Adder(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok, self.pos = nn.Embedding(VOCAB, D), nn.Embedding(BLOCK, D)
        self.blocks = nn.ModuleList([Block() for _ in range(LAYERS)])
        self.ln, self.head = nn.LayerNorm(D), nn.Linear(D, VOCAB)

    def forward(self, idx, rec=None):
        x = self.tok(idx) + self.pos(torch.arange(idx.shape[1]))
        if rec is not None:
            rec["resid.0"] = x
        for i, b in enumerate(self.blocks):
            x = b(x, rec, f"layer{i + 1}")
            if rec is not None:
                rec[f"resid.{i + 1}"] = x
        return self.head(self.ln(x))

    def readout(self, resid):
        """What the model would predict if this residual stream were the last layer's (the logit lens)."""
        return self.head(self.ln(resid))


@torch.no_grad()
def answer(model, qs):
    idx = torch.tensor([encode(f"{a}+{b}=") for a, b in qs])
    for _ in range(MAX_ANS):
        idx = torch.cat([idx, model(idx)[:, -1].argmax(-1, keepdim=True)], 1)
    outs = []
    for row in idx[:, Q_LEN:].tolist():
        s = decode(row)
        outs.append(s[:s.index(".") + 1] if "." in s else s)
    return outs


def accuracy(model, qs):
    return sum(o == f"{a + b}." for (a, b), o in zip(qs, answer(model, qs))) / len(qs)


def train(steps=6000, seed=0):
    torch.manual_seed(seed)
    rng = random.Random(seed)
    tr, te = split()
    model = Adder()
    opt = torch.optim.AdamW(model.parameters(), 1e-3, weight_decay=0.1)
    for step in range(steps + 1):
        batch = [tr[rng.randrange(len(tr))] for _ in range(128)]
        rows = [encode(text(a, b)) for a, b in batch]
        L = max(len(r) for r in rows)
        idx = torch.tensor([r + [END] * (L - len(r)) for r in rows])
        logits = model(idx[:, :-1])
        mask = torch.zeros_like(idx[:, 1:], dtype=torch.bool)
        for j, r in enumerate(rows):
            mask[j, Q_LEN - 1:len(r) - 1] = True                  # loss on the answer only
        loss = (F.cross_entropy(logits.reshape(-1, VOCAB), idx[:, 1:].reshape(-1), reduction="none").view_as(mask) * mask).sum() / mask.sum()
        opt.zero_grad(); loss.backward(); opt.step()
        if step % 1000 == 0:
            print(f"step {step}: loss {loss.item():.3f} test accuracy {accuracy(model.eval(), te):.3f}", flush=True)
            model.train()
    return model


if __name__ == "__main__":
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
    m = train()
    torch.save(m.state_dict(), "adder.pt")
    print("parameters", sum(p.numel() for p in m.parameters()))
