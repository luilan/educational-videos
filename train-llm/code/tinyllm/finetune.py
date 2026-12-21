"""tinyllm: supervised fine-tuning on (prompt, response) pairs, loss only on the response (episodes 12-13).

    python finetune.py --base MODEL.pt --data train.jsonl --out sft.pt --steps 1250 --batch 16 --lr 1e-4

Format of one example (plain text; the only special token is <|endoftext|>):
    <|endoftext|>Instruction: {prompt}\nStory: {response}<|endoftext|>
Tokens up to and including "Story:" get no loss, so the model learns to answer, not to write instructions.
"""
import argparse
import json
import math
import random
import time

import torch
from tokenizers import Tokenizer

from model import GPT, Config

FMT = "Instruction: {prompt}\nStory:"


def load(path):
    ck = torch.load(path, weights_only=False)
    m = GPT(Config(**ck["config"]))
    if ck.get("int8"):                                    # the 8-bit file made by t14_shipping/export.py
        m = torch.ao.quantization.quantize_dynamic(m.eval(), {torch.nn.Linear}, dtype=torch.qint8)
    m.load_state_dict(ck["state"] if "state" in ck else ck["model"])
    return m, ck["config"]


def encode(tk, eot, prompt, response, ctx):
    p = [eot] + tk.encode(FMT.format(prompt=prompt)).ids
    r = tk.encode(" " + response).ids + [eot]
    ids = (p + r)[:ctx + 1]
    mask = ([0] * len(p) + [1] * len(r))[:ctx + 1]
    return ids, mask


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True); ap.add_argument("--data", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--tokenizer", default=str((__import__("pathlib").Path(__file__).parent.parent / "t04_tokenizer" / "tok_4096.json")))
    ap.add_argument("--steps", type=int, default=1250); ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--lr", type=float, default=1e-4); ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    torch.set_num_threads(a.threads); torch.manual_seed(a.seed)
    tk = Tokenizer.from_file(a.tokenizer); eot = tk.token_to_id("<|endoftext|>")
    m, cfg = load(a.base)
    rows = [json.loads(l) for l in open(a.data)]
    ex = [encode(tk, eot, r["prompt"], r["response"], cfg["ctx"]) for r in rows]
    rng = random.Random(a.seed)
    opt = torch.optim.AdamW(m.parameters(), lr=a.lr, betas=(0.9, 0.95), weight_decay=0.0)
    log, t0 = [], time.time()
    m.train()
    for step in range(a.steps):
        batch = [ex[rng.randrange(len(ex))] for _ in range(a.batch)]
        L = max(len(i) for i, _ in batch)
        x = torch.full((a.batch, L), eot, dtype=torch.long); mk = torch.zeros((a.batch, L))
        for j, (ids, mask) in enumerate(batch):
            x[j, :len(ids)] = torch.tensor(ids); mk[j, :len(mask)] = torch.tensor(mask, dtype=torch.float)
        logits, _ = m(x[:, :-1])
        ll = torch.nn.functional.cross_entropy(logits.reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1), reduction="none")
        w = mk[:, 1:].reshape(-1)
        loss = (ll * w).sum() / w.sum()
        lr = a.lr * min(1, (step + 1) / 50) * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * step / a.steps)))
        for g in opt.param_groups:
            g["lr"] = lr
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        if step % 50 == 0:
            log.append({"step": step, "loss": float(loss.detach()), "time_s": time.time() - t0})
            print(f"step {step} loss {float(loss.detach()):.4f} ({time.time() - t0:.0f}s)", flush=True)
    torch.save({"config": cfg, "state": m.state_dict(), "log": log, "args": vars(a)}, a.out)


if __name__ == "__main__":
    main()
