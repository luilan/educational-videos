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
    def __init__(self, d_model: int, n_heads: int):
        super().__init__()
        assert d_model % n_heads == 0
        self.n_heads = n_heads
        self.d_head = d_model // n_heads
        self.W_q = nn.Linear(d_model, d_model, bias=False)
        self.W_k = nn.Linear(d_model, d_model, bias=False)
        self.W_v = nn.Linear(d_model, d_model, bias=False)
        self.W_o = nn.Linear(d_model, d_model, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, D = x.shape
        H, dh = self.n_heads, self.d_head
        q = self.W_q(x).view(B, T, H, dh).transpose(1, 2)
        k = self.W_k(x).view(B, T, H, dh).transpose(1, 2)
        v = self.W_v(x).view(B, T, H, dh).transpose(1, 2)
        scores = (q @ k.transpose(-2, -1)) / math.sqrt(dh)
        mask = torch.triu(torch.ones(T, T, dtype=torch.bool, device=x.device), diagonal=1)
        scores = scores.masked_fill(mask, float("-inf"))
        attn = scores.softmax(dim=-1)
        out = (attn @ v).transpose(1, 2).contiguous().view(B, T, D)
        return self.W_o(out)


class MLP(nn.Module):
    def __init__(self, d_model: int, d_ff: int):
        super().__init__()
        self.fc1 = nn.Linear(d_model, d_ff)
        self.fc2 = nn.Linear(d_ff, d_model)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.fc2(F.relu(self.fc1(x)))


class Block(nn.Module):
    def __init__(self, d_model: int, n_heads: int, d_ff: int, use_ln: bool = False, attn: bool = True):
        super().__init__()
        # Hand-written weights need exact arithmetic, so LayerNorm is replaced by the identity.
        self.ln1 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.attn = CausalSelfAttention(d_model, n_heads) if attn else None
        self.ln2 = nn.LayerNorm(d_model) if use_ln else nn.Identity()
        self.mlp = MLP(d_model, d_ff)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.attn is not None:
            x = x + self.attn(self.ln1(x))
        x = x + self.mlp(self.ln2(x))
        return x


class SimpleTransformer(nn.Module):
    """Causal transformer without LayerNorm; sizes chosen in build_model."""

    def __init__(
        self,
        vocab_size: int,
        max_seq_len: int = 32,
        d_model: int = 18,
        n_heads: int = 2,
        n_layers: int = 1,
        d_ff: tuple = (4,),
    ):
        super().__init__()
        self.vocab_size = vocab_size
        self.max_seq_len = max_seq_len
        self.d_model = d_model
        self.n_heads = n_heads
        self.n_layers = n_layers
        self.d_ff = d_ff

        self.token_emb = nn.Embedding(vocab_size, d_model)
        self.pos_emb = nn.Embedding(max_seq_len, d_model)
        self.blocks = nn.ModuleList([Block(d_model, n_heads, d_ff[i], attn=(i == 0)) for i in range(n_layers)])
        self.final_ln = nn.Identity()
        self.head = nn.Linear(d_model, vocab_size, bias=False)

    def forward(self, ids: torch.Tensor) -> torch.Tensor:
        B, T = ids.shape
        pos = torch.arange(T, device=ids.device)
        h = self.token_emb(ids) + self.pos_emb(pos)[None, :, :]
        for block in self.blocks:
            h = block(h)
        return self.head(self.final_ln(h))


# ---------------------------------------------------------------------------
# Agent's interpretable weight assignment (edit this)
# ---------------------------------------------------------------------------
# Positions: 0-4 = A's digits (most significant first), 5 = '+', 6-10 = B's digits, 11 = '=',
# 12-17 = the answer. The token at position p (11..16) predicts answer column c = 16 - p
# (c = 0 is the units column, c = 5 the final carry).
#
# Residual stream, one meaning per dimension:
VAL = 0                  # value of a digit token (0..9)
COL = 1                  # 1..5: one-hot column of an input digit (A and B digits of column i share it)
SINK = 6                 # 1 at the '=' token: an attention sink with value 0
NOCOL = 7                # 1 at positions that are not input digits or the sink ('+' and the answer)
QC = 8                   # 8..13: one-hot answer column c at the query positions 11..16
LOWER = 14               # head 0: (A mod 10^c + B mod 10^c) / 10^c, in [0, 2): >= 1 means a carry into column c
PAIR = 15                # head 1: a_c + b_c
DIGIT = 16               # MLP: carry - 10 * [a_c + b_c + carry >= 10], so PAIR + DIGIT = the answer digit
SPARE = 17               # unused (the width must split into two heads)
M = 1000.0               # "minus infinity" for attention scores
EPS = 0.5e-5             # half the smallest gap LOWER can show (10^-5 at c = 5)


def write_weights(model: SimpleTransformer, task) -> None:
    torch.manual_seed(0)
    for prm in model.parameters():
        nn.init.zeros_(prm)
    st = task.stoi
    with torch.no_grad():
        te, pe = model.token_emb.weight, model.pos_emb.weight
        for d in range(10):
            te[st[str(d)], VAL] = d
        te[st["="], SINK] = 1.0
        for p in [5] + list(range(12, model.max_seq_len)):
            pe[p, NOCOL] = 1.0
        for k in range(5):                       # A digit k and B digit k both sit in column 4 - k
            pe[k, COL + 4 - k] = 1.0
            pe[6 + k, COL + 4 - k] = 1.0
        for p in range(11, 17):
            pe[p, QC + 16 - p] = 1.0

        # ---- attention (one layer, two heads; keys: column one-hot, sink, no-column flag)
        a1 = model.blocks[0].attn
        dh = a1.d_head
        scale = math.sqrt(dh)
        Wq, Wk, Wv, Wo = a1.W_q.weight, a1.W_k.weight, a1.W_v.weight, a1.W_o.weight
        for h in range(2):
            o = h * dh
            for i in range(5):
                Wk[o + i, COL + i] = 1.0
            Wk[o + 5, SINK] = 1.0
            Wk[o + 6, NOCOL] = 1.0
        for c in range(6):
            # head 0: columns i < c score ln(10^i); the sink gets the rest of a total of 0.25 * 10^c,
            # so the head's average, times 0.25, is (A mod 10^c + B mod 10^c) / 10^c for every c.
            lower = 2 * (10 ** c - 1) / 9
            for i in range(5):
                Wq[i, QC + c] = scale * (i * math.log(10) if i < c else -M)
            Wq[5, QC + c] = scale * math.log(0.25 * 10 ** c - lower)
            Wq[6, QC + c] = -scale * M
            # head 1: score 0 for the two digits of column c (for c = 5: the sink), -M for everything else
            for i in range(5):
                Wq[dh + i, QC + c] = 0.0 if i == c else -scale * M
            Wq[dh + 5, QC + c] = 0.0 if c == 5 else -scale * M
            Wq[dh + 6, QC + c] = -scale * M
        Wv[0, VAL] = 1.0
        Wv[dh, VAL] = 1.0
        Wo[LOWER, 0] = 0.25
        Wo[PAIR, dh] = 2.0                       # mean of two digits -> their sum

        # ---- MLP, 4 neurons: two steep steps, clipped ramps of width 2 * EPS
        #      carry = [LOWER >= 1];  wrap = [PAIR + LOWER >= 10]  (= a_c + b_c + carry >= 10)
        m = model.blocks[0].mlp
        g = 1.0 / EPS
        steps = (((LOWER,), 1.0, 1.0), ((PAIR, LOWER), 10.0, -10.0))
        for n, (dims, thr, out) in enumerate(steps):
            for j, off in ((2 * n, 0.5), (2 * n + 1, -0.5)):
                for dim in dims:
                    m.fc1.weight[j, dim] = g
                m.fc1.bias[j] = -g * (thr - EPS) + off
            m.fc2.weight[DIGIT, 2 * n] = out
            m.fc2.weight[DIGIT, 2 * n + 1] = -out

        # ---- unembedding: with u = PAIR + DIGIT (the answer digit), score_d = 2 d u - d^2 = u^2 - (u - d)^2,
        #      largest for d = u. The constant -d^2 comes from the one-hot QC, which sums to 1 at answer positions.
        for d in range(10):
            row = model.head.weight[st[str(d)]]
            row[PAIR] = 2.0 * d
            row[DIGIT] = 2.0 * d
            for c in range(6):
                row[QC + c] = -float(d * d)


model_shorthand_name = "OneLayerFourNeurons"
model_description = ("One layer: head 0 reads all lower columns by place value, normalised to (A_low+B_low)/10^c; head 1 "
                     "reads a_c+b_c; 4 ReLUs make carry=[lower>=1] and wrap=[pair+lower>=10]; digit = pair+carry-10*wrap, "
                     "read out with scores 2du-d^2.")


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
