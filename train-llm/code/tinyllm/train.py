"""tinyllm: the training loop used throughout the series.

    python train.py --train data/train.bin --valid data/valid.bin --dtype uint8 --vocab 256 \
        --d 128 --layers 4 --heads 4 --ctx 256 --batch 16 --steps 3000 --lr 1e-3 --out run.json [--save model.pt]

Data are token ids stored as a flat binary file (numpy memmap). Each step samples `batch` random windows of `ctx + 1`
tokens. AdamW (betas 0.9/0.95, weight decay 0.1 on matrices only), linear warmup then cosine decay to 10% of the peak
learning rate, gradient clipping at 1.0. Every `--eval-every` steps the loss is measured on the same fixed 64 windows
of the validation file, so curves from different runs are directly comparable.
"""
import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
import torch

from model import GPT, Config


def get_args(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--train", required=True); p.add_argument("--valid", required=True)
    p.add_argument("--dtype", default="uint16"); p.add_argument("--vocab", type=int, default=4096)
    p.add_argument("--d", type=int, default=128); p.add_argument("--layers", type=int, default=4)
    p.add_argument("--heads", type=int, default=4); p.add_argument("--ctx", type=int, default=256)
    p.add_argument("--batch", type=int, default=16); p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--lr", type=float, default=1e-3); p.add_argument("--warmup", type=int, default=100)
    p.add_argument("--eval-every", type=int, default=250); p.add_argument("--seed", type=int, default=0)
    p.add_argument("--threads", type=int, default=8); p.add_argument("--out", required=True)
    p.add_argument("--save", default=None)
    return p.parse_args(argv)


def lr_at(step, a):
    if step < a.warmup:
        return a.lr * (step + 1) / a.warmup
    t = (step - a.warmup) / max(1, a.steps - a.warmup)
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * t)))


def main(argv=None):
    a = get_args(argv)
    torch.set_num_threads(a.threads)
    torch.manual_seed(a.seed)
    tr = np.memmap(a.train, dtype=a.dtype, mode="r")
    va = np.memmap(a.valid, dtype=a.dtype, mode="r")
    c = Config(vocab=a.vocab, ctx=a.ctx, d=a.d, layers=a.layers, heads=a.heads)
    m = GPT(c)
    decay = [p for n, p in m.named_parameters() if p.dim() >= 2]
    no_decay = [p for n, p in m.named_parameters() if p.dim() < 2]
    opt = torch.optim.AdamW([{"params": decay, "weight_decay": 0.1}, {"params": no_decay, "weight_decay": 0.0}],
                            lr=a.lr, betas=(0.9, 0.95))
    g = np.random.default_rng(a.seed)
    gv = np.random.default_rng(12345)
    vstarts = gv.integers(0, len(va) - a.ctx - 1, 64)
    xv = torch.from_numpy(np.stack([va[s:s + a.ctx + 1].astype(np.int64) for s in vstarts]))

    def evaluate():
        m.eval()
        with torch.no_grad():
            _, l = m(xv[:, :-1], xv[:, 1:])
        m.train()
        return float(l)

    log = {"args": vars(a), "config": c.dict(), "params": m.n_params(False), "params_non_embedding": m.n_params(),
           "train_tokens_available": int(len(tr)), "curve": []}
    t0 = time.time()
    for step in range(a.steps + 1):
        if step % a.eval_every == 0 or step == a.steps:
            vl = evaluate()
            log["curve"].append({"step": step, "tokens": step * a.batch * a.ctx, "valid_loss": vl, "time_s": time.time() - t0})
            print(f"step {step:6d}  tokens {step * a.batch * a.ctx / 1e6:7.2f}M  valid loss {vl:.4f}  ({time.time() - t0:.0f}s)", flush=True)
            Path(a.out).write_text(json.dumps(log, indent=1))
        if step == a.steps:
            break
        starts = g.integers(0, len(tr) - a.ctx - 1, a.batch)
        x = torch.from_numpy(np.stack([tr[s:s + a.ctx + 1].astype(np.int64) for s in starts]))
        for pg in opt.param_groups:
            pg["lr"] = lr_at(step, a)
        _, loss = m(x[:, :-1], x[:, 1:])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        gn = torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        opt.step()
        if step % 50 == 0:
            log.setdefault("train", []).append({"step": step, "loss": float(loss.detach()), "grad_norm": float(gn), "lr": lr_at(step, a)})
    log["seconds"] = time.time() - t0
    Path(a.out).write_text(json.dumps(log, indent=1))
    if a.save:
        torch.save({"config": c.dict(), "state": m.state_dict()}, a.save)


if __name__ == "__main__":
    main()
