"""tinyllm: preference tuning with DPO (Rafailov et al. 2023), episode 13.

    python dpo.py pairs --sft SFT.pt --data train.jsonl --out pairs.jsonl --prompts 600 --k 8
    python dpo.py train --sft SFT.pt --pairs pairs.jsonl --out dpo.pt --beta 0.1 --lr 5e-6 --epochs 1

pairs: for each prompt, the SFT model writes k stories (temperature 1.0, top-50, in one batch with a KV cache); each is scored by how
many of the 3 required words it uses; the best and the worst become a (chosen, rejected) pair if their scores differ.
train: DPO loss  -log sigmoid( beta * [ (log pi(chosen) - log ref(chosen)) - (log pi(rejected) - log ref(rejected)) ] )
with the SFT model frozen as the reference; log-probabilities are summed over the story tokens only.
"""
import argparse
import json
import random
import re
import time

import torch
import torch.nn.functional as F
from tokenizers import Tokenizer

from fastgen import generate_cached_batch
from finetune import FMT, load


def score(story, words):
    return sum(bool(re.search(rf"\b{re.escape(w)}\b", story, re.I)) for w in words)


def make_pairs(a, tk, eot):
    m, cfg = load(a.sft); m.eval()
    rows = [json.loads(l) for l in open(a.data)]
    rng = random.Random(a.seed)
    rows = rng.sample(rows, a.prompts)
    out, t0, kept = open(a.out, "w"), time.time(), 0
    for i, r in enumerate(rows):
        p = [eot] + tk.encode(FMT.format(prompt=r["prompt"])).ids
        torch.manual_seed(a.seed * 100000 + i)
        gen = generate_cached_batch(m, p, a.k, 200, temperature=1.0, top_k=50, eot=eot)
        stories = [tk.decode(ids) for ids in gen]
        sc = [score(s, r["words"]) for s in stories]
        best, worst = max(range(a.k), key=lambda j: sc[j]), min(range(a.k), key=lambda j: sc[j])
        if sc[best] > sc[worst]:
            out.write(json.dumps({"prompt": r["prompt"], "words": r["words"], "chosen": stories[best], "rejected": stories[worst],
                                  "scores": [sc[best], sc[worst]], "all_scores": sc}) + "\n")
            kept += 1
        if i % 50 == 0:
            print(f"{i}/{len(rows)} prompts, {kept} pairs ({time.time() - t0:.0f}s)", flush=True)
    out.close()


def seq_logp(m, tk, eot, prompt, story, ctx):
    p = [eot] + tk.encode(FMT.format(prompt=prompt)).ids
    r = tk.encode(" " + story).ids + [eot]
    ids = (p + r)[:ctx + 1]
    x = torch.tensor([ids])
    logits, _ = m(x[:, :-1])
    lp = F.log_softmax(logits[0], -1).gather(1, x[0, 1:, None])[:, 0]
    return lp[len(p) - 1:].sum()


def train(a, tk, eot):
    pol, cfg = load(a.sft); ref, _ = load(a.sft); ref.eval()
    for q in ref.parameters():
        q.requires_grad_(False)
    pairs = [json.loads(l) for l in open(a.pairs)]
    opt = torch.optim.AdamW(pol.parameters(), lr=a.lr, weight_decay=0.0)
    rng = random.Random(a.seed)
    log, t0, step = [], time.time(), 0
    for ep in range(a.epochs):
        rng.shuffle(pairs)
        for i in range(0, len(pairs), a.batch):
            batch = pairs[i:i + a.batch]
            losses, margins = [], []
            for pr in batch:
                pc = seq_logp(pol, tk, eot, pr["prompt"], pr["chosen"], cfg["ctx"])
                prj = seq_logp(pol, tk, eot, pr["prompt"], pr["rejected"], cfg["ctx"])
                with torch.no_grad():
                    rc = seq_logp(ref, tk, eot, pr["prompt"], pr["chosen"], cfg["ctx"])
                    rr = seq_logp(ref, tk, eot, pr["prompt"], pr["rejected"], cfg["ctx"])
                z = a.beta * ((pc - rc) - (prj - rr))
                losses.append(-F.logsigmoid(z)); margins.append(float(z.detach()))
            loss = torch.stack(losses).mean()
            opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(pol.parameters(), 1.0); opt.step()
            log.append({"step": step, "loss": float(loss.detach()), "margin": sum(margins) / len(margins),
                        "acc": sum(z > 0 for z in margins) / len(margins), "time_s": time.time() - t0})
            if step % 10 == 0:
                print(f"step {step} loss {log[-1]['loss']:.4f} margin {log[-1]['margin']:.3f} acc {log[-1]['acc']:.2f} ({time.time() - t0:.0f}s)", flush=True)
            step += 1
    torch.save({"config": cfg, "state": pol.state_dict(), "log": log, "args": vars(a)}, a.out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["pairs", "train"])
    ap.add_argument("--sft", required=True); ap.add_argument("--data"); ap.add_argument("--pairs"); ap.add_argument("--out", required=True)
    ap.add_argument("--prompts", type=int, default=600); ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--beta", type=float, default=0.1); ap.add_argument("--lr", type=float, default=5e-6)
    ap.add_argument("--epochs", type=int, default=1); ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--threads", type=int, default=8); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--tokenizer", default=str((__import__("pathlib").Path(__file__).parent.parent / "t04_tokenizer" / "tok_4096.json")))
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    tk = Tokenizer.from_file(a.tokenizer); eot = tk.token_to_id("<|endoftext|>")
    (make_pairs if a.mode == "pairs" else train)(a, tk, eot)


if __name__ == "__main__":
    main()
