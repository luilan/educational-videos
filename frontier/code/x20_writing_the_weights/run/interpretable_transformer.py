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
    """Heads with their own query/key size (d_qk) and value size (d_v), instead of d_model / n_heads for both."""

    def __init__(self, d_model: int, n_heads: int, d_qk: int = 7, d_v: int = 1):
        super().__init__()
        self.n_heads, self.d_head, self.d_v = n_heads, d_qk, d_v
        self.W_q = nn.Linear(d_model, n_heads * d_qk, bias=False)
        self.W_k = nn.Linear(d_model, n_heads * d_qk, bias=False)
        self.W_v = nn.Linear(d_model, n_heads * d_v, bias=False)
        self.W_o = nn.Linear(n_heads * d_v, d_model, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        B, T, D = x.shape
        H, dh, dv = self.n_heads, self.d_head, self.d_v
        q = self.W_q(x).view(B, T, H, dh).transpose(1, 2)
        k = self.W_k(x).view(B, T, H, dh).transpose(1, 2)
        v = self.W_v(x).view(B, T, H, dv).transpose(1, 2)
        scores = (q @ k.transpose(-2, -1)) / math.sqrt(dh)
        mask = torch.triu(torch.ones(T, T, dtype=torch.bool, device=x.device), diagonal=1)
        scores = scores.masked_fill(mask, float("-inf"))
        attn = scores.softmax(dim=-1)
        out = (attn @ v).transpose(1, 2).contiguous().view(B, T, H * dv)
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
        d_model: int = 16,
        n_heads: int = 2,
        n_layers: int = 2,
        d_ff: tuple = (2, 2),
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
        # layer 1: attention + MLP; layer 2: MLP only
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
LOW = 14                 # head 0 output: (A mod 10^c + B mod 10^c) / Z  (all lower columns, by place value)
PAIR = 15                # head 1 writes a_c + b_c; MLP 1 adds the carry; MLP 2 subtracts 10 if that reached 10:
                         # after layer 2 this one dimension holds the answer digit
Z = 25000.0              # head 0 always spreads exactly this much weight (the sink takes the rest)
M = 1000.0               # "minus infinity" for attention scores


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

        # ---- layer 1 attention. Head 0 (query/key dims 0-6): weighted sum of all lower columns; head 1 (7-13): column c.
        a1 = model.blocks[0].attn
        dh = a1.d_head
        scale = math.sqrt(dh)
        Wq, Wk, Wv, Wo = a1.W_q.weight, a1.W_k.weight, a1.W_v.weight, a1.W_o.weight
        for h in range(2):                       # keys, same features in both heads
            o = h * dh
            for i in range(5):
                Wk[o + i, COL + i] = 1.0
            Wk[o + 5, SINK] = 1.0
            Wk[o + 6, NOCOL] = 1.0
        for c in range(6):
            Zc = 2 * (10 ** c - 1) / 9           # weight that columns below c receive with scores ln(10^i)
            # head 0: column i < c scores ln(10^i), columns >= c and non-digits -M, the sink ln(Z - Zc).
            # Every score is set directly (no +M - M cancellation, which cost float32 precision in attempt 1).
            for i in range(5):
                Wq[i, QC + c] = scale * (i * math.log(10) if i < c else -M)
            Wq[5, QC + c] = scale * math.log(Z - Zc)
            Wq[6, QC + c] = -scale * M
            # head 1: score 0 for the two digits of column c (for c = 5: the sink), -M for everything else
            for i in range(5):
                Wq[dh + i, QC + c] = 0.0 if i == c else -scale * M
            Wq[dh + 5, QC + c] = 0.0 if c == 5 else -scale * M
            Wq[dh + 6, QC + c] = -scale * M
        Wv[0, VAL] = 1.0                         # each head's single value: the digit
        Wv[1, VAL] = 1.0
        Wo[LOW, 0] = Z                           # undo the normalisation: LOW = A_low + B_low
        Wo[PAIR, 1] = 2.0                        # mean of two digits -> their sum

        # ---- layer 1 MLP: carry = [A_low + B_low >= 10^c], a steep ramp clipped to 0..1
        m1 = model.blocks[0].mlp
        for c in range(6):
            m1.fc1.weight[0, QC + c] = -(10 ** c - 0.5) * 2 + 0.5
            m1.fc1.weight[1, QC + c] = -(10 ** c - 0.5) * 2 - 0.5
        m1.fc1.weight[0, LOW] = 2.0
        m1.fc1.weight[1, LOW] = 2.0
        m1.fc2.weight[PAIR, 0] = 1.0
        m1.fc2.weight[PAIR, 1] = -1.0

        # ---- layer 2 MLP: v = a_c + b_c + carry (0..19); digit = v - 10 * [v >= 10], one steep step
        m2 = model.blocks[1].mlp
        for j, bias in ((0, -9.0), (1, -10.0)):  # ReLU(v - 9) - ReLU(v - 10) = [v >= 10] at integers
            m2.fc1.weight[j, PAIR] = 1.0
            m2.fc1.bias[j] = bias
        m2.fc2.weight[PAIR, 0] = -10.0
        m2.fc2.weight[PAIR, 1] = 10.0
        # ---- unembedding: with u = PAIR (now the answer digit), score_d = 2 d u - d^2 = u^2 - (u - d)^2,
        #      largest for d = u. The constant -d^2 comes from the one-hot QC, which sums to 1 at answer positions.
        for d in range(10):
            row = model.head.weight[st[str(d)]]
            row[PAIR] = 2.0 * d
            for c in range(6):
                row[QC + c] = -float(d * d)


model_shorthand_name = "SlimHeads"
model_description = ("Heads with 7 query/key dims and 1 value dim each. Width 16: carry and the -10 wrap are added into the pair dimension, which ends as the answer digit. Mod 10 as one step (2 ReLUs), digit read out with scores 2du - d^2, no attention in layer 2. Head 0 sums all lower columns by place value (weights 10^i via ln(10^i) scores, sink fills the rest) "
                     "so the carry is one threshold; head 1 fetches a_c+b_c; MLP1 thresholds the carry; MLP2 does mod 10 "
                     "with ReLU bumps. No LayerNorm.")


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
