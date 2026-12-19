"""
Interpretable transformer for character-level sequence tasks.

The agent edits this file. The default task is 5-digit addition (`add5`):
prompt "12345+67890=" -> answer "080235".

Rules of the game:
  * You may modify the `SimpleTransformer` architecture and `write_weights()`.
  * You may NOT train the model — no gradient steps, no optimizer, no fitting.
  * You may write weight tensors directly (constants, NumPy arrays, hand-built
    circuits, etc.) inside `write_weights()`.
  * `write_weights()` runs once at model construction. It must leave every
    parameter of `SimpleTransformer` populated.

Usage:
    uv run interpretable_transformer.py
    uv run interpretable_transformer.py --task add5 --n-samples 500
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

sys.path.insert(0, os.path.dirname(__file__))
from src.eval import evaluate, plot_accuracy_over_iterations
import src.task

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
OVERALL_CSV = os.path.join(RESULTS_DIR, "overall_results.csv")
OVERALL_CSV_COLS = ["task", "accuracy", "status", "model_shorthand_name", "n_params", "description"]


# ---------------------------------------------------------------------------
# Architecture (edit freely — but NO TRAINING)
# ---------------------------------------------------------------------------

class CausalSelfAttention(nn.Module):
    """Multi-head causal attention with separate q/k width and value width; no score scaling."""

    def __init__(self, d_model: int, n_heads: int, d_qk: int, d_v: int):
        super().__init__()
        self.n_heads, self.d_qk, self.d_v = n_heads, d_qk, d_v
        self.W_q = nn.Linear(d_model, n_heads * d_qk, bias=False)
        self.W_k = nn.Linear(d_model, n_heads * d_qk, bias=False)
        self.W_v = nn.Linear(d_model, n_heads * d_v, bias=False)
        self.W_o = nn.Linear(n_heads * d_v, d_model, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, D = x.shape
        H = self.n_heads
        q = self.W_q(x).view(B, T, H, self.d_qk).transpose(1, 2)
        k = self.W_k(x).view(B, T, H, self.d_qk).transpose(1, 2)
        v = self.W_v(x).view(B, T, H, self.d_v).transpose(1, 2)
        scores = q @ k.transpose(-2, -1)
        mask = torch.triu(torch.ones(T, T, dtype=torch.bool, device=x.device), diagonal=1)
        scores = scores.masked_fill(mask, float("-inf"))
        attn = scores.softmax(dim=-1)
        out = (attn @ v).transpose(1, 2).contiguous().view(B, T, H * self.d_v)
        return self.W_o(out)


class MLP(nn.Module):
    def __init__(self, d_model: int, d_ff: int):
        super().__init__()
        self.fc1 = nn.Linear(d_model, d_ff)
        self.fc2 = nn.Linear(d_ff, d_model)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.fc2(F.relu(self.fc1(x)))


class Block(nn.Module):
    """No LayerNorm. attn may be absent (n_heads == 0)."""

    def __init__(self, d_model: int, n_heads: int, d_qk: int, d_v: int, d_ff: int):
        super().__init__()
        self.attn = CausalSelfAttention(d_model, n_heads, d_qk, d_v) if n_heads > 0 else None
        self.mlp = MLP(d_model, d_ff)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.attn is not None:
            x = x + self.attn(x)
        x = x + self.mlp(x)
        return x


class SimpleTransformer(nn.Module):
    """2-layer causal transformer, width 16, no LayerNorm."""

    def __init__(self, vocab_size: int, max_seq_len: int = 32, d_model: int = 16):
        super().__init__()
        self.vocab_size = vocab_size
        self.max_seq_len = max_seq_len
        self.d_model = d_model
        self.token_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Embedding(max_seq_len, d_model)
        self.blocks = nn.ModuleList([
            Block(d_model, n_heads=2, d_qk=7, d_v=1, d_ff=2),
            Block(d_model, n_heads=0, d_qk=0, d_v=0, d_ff=2),
        ])
        self.head = nn.Linear(d_model, vocab_size, bias=False)

    def forward(self, ids: torch.Tensor) -> torch.Tensor:
        B, T = ids.shape
        pos = torch.arange(T, device=ids.device)
        h = self.token_emb(ids) + self.pos_emb(pos)[None, :, :]
        for block in self.blocks:
            h = block(h)
        return self.head(h)


# ---------------------------------------------------------------------------
# Agent's interpretable weight assignment (edit this)
# ---------------------------------------------------------------------------

# residual layout
VAL, ONE, COL0, OTHER, LDIM, VDIM = 0, 1, 2, 8, 9, 10   # COL0..COL0+5 = column one-hot c=0..5
NEG = -1000.0
Z = 25000.0


def write_weights(model: SimpleTransformer, task) -> None:
    torch.manual_seed(0)
    with torch.no_grad():
        for p in model.parameters():
            p.zero_()
        D = model.d_model
        stoi = task.stoi
        # token embedding: digit value; constant 1 carried by tokens
        te = model.token_emb.weight
        for d in range(10):
            te[stoi[str(d)], VAL] = float(d)
        for t in range(model.vocab_size):
            te[t, ONE] = 1.0
        # position embedding: column one-hot. A digit pos i -> column 4-i, B digit pos 6+i -> 4-i,
        # '=' (pos 11) and query position 11+j -> column 5-j. '+' and answer positions -> OTHER.
        pe = model.pos_emb.weight
        for p in range(model.max_seq_len):
            if p <= 4:
                col = 4 - p
            elif 6 <= p <= 10:
                col = 10 - p
            elif 11 <= p <= 16:
                col = 16 - p
            else:
                col = None
            if col is not None:
                pe[p, COL0 + col] = 1.0
            if p == 5 or p >= 12:
                pe[p, OTHER] = 1.0

        attn = model.blocks[0].attn
        dq = attn.d_qk
        # head 0 (place-value sum of lower columns) and head 1 (column c digits), both:
        # q = [onehot(c) (6), 1];  k_j = score for query column j;  k_6 = -1000 * OTHER
        for h in range(2):
            o = h * dq
            for j in range(6):
                attn.W_q.weight[o + j, COL0 + j] = 1.0
            attn.W_q.weight[o + 6, ONE] = 1.0
            attn.W_k.weight[o + 6, OTHER] = NEG
            for c in range(6):          # query column
                for i in range(6):      # key column (5 = '=' token)
                    if h == 0:
                        if i == 5:
                            s = math.log(Z - 2 * (10 ** c - 1) / 9)
                        elif i < c:
                            s = math.log(10.0 ** i)
                        else:
                            s = NEG
                    else:
                        s = 0.0 if i == c else NEG
                    attn.W_k.weight[o + c, COL0 + i] = s
                # keys with no column (only '+') : -1000 via OTHER already
            attn.W_v.weight[h, VAL] = 1.0
        attn.W_o.weight[LDIM, 0] = Z
        attn.W_o.weight[VDIM, 1] = 2.0

        # MLP 1: carry = relu(2(L-10^c)+1.5) - relu(2(L-10^c)+0.5), added to v
        m1 = model.blocks[0].mlp
        for n, off in enumerate((1.5, 0.5)):
            m1.fc1.weight[n, LDIM] = 2.0
            for c in range(6):
                m1.fc1.weight[n, COL0 + c] = -2.0 * 10 ** c + off
        m1.fc2.weight[VDIM, 0] = 1.0
        m1.fc2.weight[VDIM, 1] = -1.0

        # MLP 2: v -> v - 10(relu(v-9) - relu(v-10))
        m2 = model.blocks[1].mlp
        m2.fc1.weight[0, VDIM] = 1.0
        m2.fc1.bias[0] = -9.0
        m2.fc1.weight[1, VDIM] = 1.0
        m2.fc1.bias[1] = -10.0
        m2.fc2.weight[VDIM, 0] = -10.0
        m2.fc2.weight[VDIM, 1] = 10.0

        # unembedding: score(d) = 2 d v - d^2 ; non-digit tokens -1000
        W = model.head.weight
        for t in range(model.vocab_size):
            ch = task.itos[t]
            if ch.isdigit():
                d = int(ch)
                W[t, VDIM] = 2.0 * d
                W[t, ONE] = -float(d * d)
            else:
                W[t, ONE] = NEG


# A unique shorthand name + 1-2 sentence description of what this attempt does.
# Used as the row identifier in results/overall_results.csv.
model_shorthand_name = "TextBottleneckRebuildAdd5"
model_description = ("Rebuilt from a 200-word description: width-16 2-layer no-LN transformer; head 0 sums lower "
                     "columns by place value via ln(10^i) scores, head 1 sums column digits, MLP1 carry, MLP2 mod 10.")


# ---------------------------------------------------------------------------
# Evaluation harness (do not edit below)
# ---------------------------------------------------------------------------

def upsert_overall_results(rows: list[dict], results_dir: str) -> None:
    os.makedirs(results_dir, exist_ok=True)
    path = os.path.join(results_dir, "overall_results.csv")
    new_keys = {(r["model_shorthand_name"], r["task"]) for r in rows}
    existing: list[dict] = []
    if os.path.exists(path):
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                if (row.get("model_shorthand_name"), row.get("task")) not in new_keys:
                    existing.append(row)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OVERALL_CSV_COLS)
        writer.writeheader()
        writer.writerows(existing + [{k: r.get(k, "") for k in OVERALL_CSV_COLS} for r in rows])
    print(f"Overall results saved → {path}")



def build_model(task) -> SimpleTransformer:
    max_seq_len = max(task.seq_len, 16)
    model = SimpleTransformer(vocab_size=task.vocab_size, max_seq_len=max_seq_len)
    write_weights(model, task)
    model.eval()
    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", help="Task name (see src/task.py)", choices=list(src.task.TASK_REGISTRY.keys()))
    parser.add_argument("--n-samples", type=int, default=200)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    t0 = time.time()
    task = src.task.get_task(args.task)
    model = build_model(task).to(args.device)

    accuracy, _ = evaluate(
        model, task, n_samples=args.n_samples, seed=args.seed,
        device=args.device, verbose=args.verbose,
    )

    n_params = sum(p.numel() for p in model.parameters())

    upsert_overall_results([{
        "task":        args.task,
        "accuracy":    f"{accuracy:.4f}",
        "status":      "",
        "model_shorthand_name":  model_shorthand_name,
        "n_params":    f"{n_params:.2e}",
        "description": model_description,
    }], RESULTS_DIR)
    plot_accuracy_over_iterations(RESULTS_DIR)

    print()
    print("---")
    print(f"task:          {args.task}")
    print(f"accuracy:      {accuracy:.4f}  ({int(round(accuracy * args.n_samples))}/{args.n_samples})")
    print(f"total_seconds: {time.time() - t0:.1f}s")
