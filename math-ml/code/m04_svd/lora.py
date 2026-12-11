"""LoRA vs full fine-tuning: is a low-rank change enough?

    python lora.py            # writes lora_results.json (about 10 minutes on a CPU)

GPT-2 small, fine-tuned on Shakespeare (tiny_shakespeare.txt: first 90% for training, last 10% held out) for 150 steps
of 8 x 128 tokens, three ways: every weight (full), and LoRA (W + A B, A: in x r, B: r x out, on every attention and
MLP input matrix) with rank 1 and rank 8. Held-out loss before and after, trainable parameters, and the SVD of the
full fine-tune's change to one matrix.
"""
import copy
import json
import time

import numpy as np
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
torch.manual_seed(0)
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
ids = torch.tensor(tok(open("tiny_shakespeare.txt").read()).input_ids)
cut = int(0.9 * len(ids))
train, held = ids[:cut], ids[cut:]
g = torch.Generator().manual_seed(0)
held_starts = torch.randint(0, len(held) - 257, (24,), generator=g)
STEPS, B, T = 150, 8, 128


def held_loss(model):
    model.eval()
    with torch.no_grad():
        x = torch.stack([held[s:s + 256] for s in held_starts])
        return model(x, labels=x).loss.item()


class LoRA(torch.nn.Module):
    def __init__(self, conv, r):
        super().__init__()
        self.conv = conv
        nin, nout = conv.weight.shape
        self.A = torch.nn.Parameter(torch.randn(nin, r) / np.sqrt(nin))
        self.B = torch.nn.Parameter(torch.zeros(r, nout))

    def forward(self, x):
        return self.conv(x) + (x @ self.A) @ self.B


def run(mode, r=None):
    model = GPT2LMHeadModel.from_pretrained("openai-community/gpt2")
    if mode == "lora":
        for p in model.parameters():
            p.requires_grad_(False)
        for blk in model.transformer.h:
            blk.attn.c_attn = LoRA(blk.attn.c_attn, r)
            blk.mlp.c_fc = LoRA(blk.mlp.c_fc, r)
    params = [p for p in model.parameters() if p.requires_grad]
    n_train = sum(p.numel() for p in params)
    opt = torch.optim.AdamW(params, lr=1e-4 if mode == "full" else 2e-3, weight_decay=0.0)
    before = held_loss(model)
    gt = torch.Generator().manual_seed(1)
    t0 = time.time()
    model.train()
    for step in range(STEPS):
        st = torch.randint(0, len(train) - T - 1, (B,), generator=gt)
        x = torch.stack([train[s:s + T] for s in st])
        loss = model(x, labels=x).loss
        opt.zero_grad()
        loss.backward()
        opt.step()
    after = held_loss(model)
    print(f"{mode:4s} r={r}: trainable {n_train:,}  held-out loss {before:.4f} -> {after:.4f}  ({time.time() - t0:.0f}s)")
    return model, {"mode": mode, "r": r, "trainable": n_train, "before": before, "after": after}


res = {"steps": STEPS, "batch": B, "tokens_per_seq": T, "train_tokens": int(cut), "held_tokens": int(len(held))}
rows = []
full_model, row = run("full")
rows.append(row)
for r in (1, 8):
    rows.append(run("lora", r)[1])
full_gain = rows[0]["before"] - rows[0]["after"]
for row in rows:
    row["gain_share"] = (row["before"] - row["after"]) / full_gain
    row["param_share"] = row["trainable"] / rows[0]["trainable"]
res["rows"] = rows
base = GPT2LMHeadModel.from_pretrained("openai-community/gpt2")
D = (full_model.transformer.h[5].mlp.c_fc.weight - base.transformer.h[5].mlp.c_fc.weight).detach().double()
s = torch.linalg.svdvals(D)
sw = torch.linalg.svdvals(base.transformer.h[5].mlp.c_fc.weight.detach().double())
e = lambda s, k: float((s[:k] ** 2).sum() / (s ** 2).sum())
res["full_delta_h5_c_fc"] = {"rel_change": float(D.norm() / base.transformer.h[5].mlp.c_fc.weight.norm()),
                             "top1": e(s, 1), "top8": e(s, 8), "top64": e(s, 64),
                             "weight_top1": e(sw, 1), "weight_top8": e(sw, 8), "weight_top64": e(sw, 64)}
print("full fine-tune change to h.5.mlp.c_fc:", {k: round(v, 4) for k, v in res["full_delta_h5_c_fc"].items()})
json.dump(res, open("lora_results.json", "w"), indent=1)
