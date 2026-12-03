"""Episode 10: induction heads, trained from scratch (Olsson et al., "In-context Learning and Induction Heads", 2022).

A 2-layer, attention-only transformer (4 heads per layer, 64 dimensions, no MLPs), next-token prediction on sequences
of 48 random tokens (vocabulary 64) in which a segment of 16 tokens appears twice: the first copy starts at a random
position in 0-7, the second copy a random 17-25 positions later, so the distance between copies changes from sequence to
sequence. Inside the second copy the next token can be predicted by copying: [A][B] … [A] → [B]; elsewhere it cannot.
(A first version always placed the copy at the same distance; a 1-layer model then solved it from position alone, with
no induction head: see log_fixed_offset.txt.) Every 100 steps, on 256 fresh test sequences:
  loss on predictable positions (inside the second copy, after its first token) and on unpredictable ones
  previous-token score of each layer-1 head: attention from position i to i−1
  induction score of each layer-2 head: attention from a position inside the second copy to the position just after
  the earlier copy of its token
After training: ablate each head (zero its output) and measure the second-half loss; and a 1-layer model as a control
(induction needs two heads in two layers).

    python induction.py      # ~5 min on a CPU → induction.json
"""
import json
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

V, SEG, D, H = 64, 16, 64, 4
T = 48


class AttnOnly(nn.Module):
    def __init__(self, layers=2):
        super().__init__()
        self.tok, self.pos = nn.Embedding(V, D), nn.Embedding(T, D)
        self.qkv = nn.ModuleList([nn.Linear(D, 3 * D) for _ in range(layers)])
        self.out = nn.ModuleList([nn.Linear(D, D) for _ in range(layers)])
        self.ln = nn.LayerNorm(D)
        self.head = nn.Linear(D, V)
        self.register_buffer("mask", torch.triu(torch.ones(T, T, dtype=torch.bool), 1))

    def forward(self, idx, ablate=None, rec=None):
        B, L = idx.shape
        x = self.tok(idx) + self.pos(torch.arange(L))
        for l, (qkv, out) in enumerate(zip(self.qkv, self.out)):
            q, k, v = qkv(x).view(B, L, 3, H, D // H).permute(2, 0, 3, 1, 4)
            att = ((q @ k.transpose(-1, -2)) / (D // H) ** 0.5).masked_fill(self.mask[:L, :L], float("-inf")).softmax(-1)
            if rec is not None:
                rec[l] = att
            heads = att @ v                                            # [B, H, L, d]
            if ablate is not None and ablate[0] == l:
                heads[:, ablate[1]] = 0
            x = x + out(heads.transpose(1, 2).reshape(B, L, D))
        return self.head(self.ln(x))


def batch(g, n):
    """Random tokens with one segment repeated; returns tokens and, per sequence, the two start positions."""
    x = torch.randint(V, (n, T), generator=g)
    a = torch.randint(0, 8, (n,), generator=g)
    gap = torch.randint(17, 26, (n,), generator=g)          # 17-25: the second copy ends by position 48
    for i in range(n):
        s1, s2 = a[i].item(), a[i].item() + gap[i].item()
        x[i, s2:s2 + SEG] = x[i, s1:s1 + SEG]
    return x, a, a + gap


def evaluate(model, data):
    seqs, s1, s2 = data
    with torch.no_grad():
        rec = {}
        logits = model(seqs[:, :-1], rec=rec)
        loss = F.cross_entropy(logits.reshape(-1, V), seqs[:, 1:].reshape(-1), reduction="none").view(seqs.shape[0], -1)
        L = seqs.shape[1] - 1
        pred_mask = torch.zeros_like(loss, dtype=torch.bool)
        ind = [0.0] * H
        n_ind = 0
        for i in range(seqs.shape[0]):
            # predicting token at position p (logit row p-1) is possible for p in s2+1 .. s2+SEG-1
            pred_mask[i, s2[i]:s2[i] + SEG - 1] = True
        pred, unpred = loss[pred_mask].mean().item(), loss[~pred_mask].mean().item()
        prev = [rec[0][:, h, torch.arange(1, L), torch.arange(0, L - 1)].mean().item() for h in range(H)]
        if 1 in rec:
            for i in range(seqs.shape[0]):
                q = torch.arange(s2[i] + 1, s2[i] + SEG - 1)            # query positions inside the second copy
                k = q - (s2[i] - s1[i]) + 1                              # just after the earlier copy of the same token
                for h in range(H):
                    ind[h] += rec[1][i, h, q, k].sum().item()
                n_ind += len(q)
            ind = [x / n_ind for x in ind]
        else:
            ind = []
    return pred, unpred, prev, ind


def train(layers, steps=4000, seed=0):
    torch.manual_seed(seed)
    g, gt = torch.Generator().manual_seed(seed), torch.Generator().manual_seed(1234)
    model = AttnOnly(layers)
    opt = torch.optim.Adam(model.parameters(), 1e-3)
    test = batch(gt, 256)
    curve = []
    for step in range(steps + 1):
        if step % 100 == 0:
            p, u, prev, ind = evaluate(model.eval(), test)
            curve.append({"step": step, "loss_predictable": p, "loss_unpredictable": u, "prev_token": prev, "induction": ind})
            model.train()
        if step == steps:
            break
        x, _, _ = batch(g, 128)
        loss = F.cross_entropy(model(x[:, :-1]).reshape(-1, V), x[:, 1:].reshape(-1))
        opt.zero_grad(); loss.backward(); opt.step()
    return model, test, curve


def main():
    torch.set_num_threads(4)
    t0 = time.time()
    model, test, curve = train(2)
    out = {"vocab": V, "segment": SEG, "length": T, "curve": curve}
    for c in curve[::5]:
        print(f"step {c['step']}: loss predictable {c['loss_predictable']:.2f} unpredictable {c['loss_unpredictable']:.2f} "
              f"prev {[round(x, 2) for x in c['prev_token']]} ind {[round(x, 2) for x in c['induction']]}", flush=True)
    base, _, _, _ = evaluate(model.eval(), test)
    ablation = {}
    seqs, s1, s2 = test
    with torch.no_grad():
        for l in (0, 1):
            for h in range(H):
                logits = model(seqs[:, :-1], ablate=(l, h))
                loss = F.cross_entropy(logits.reshape(-1, V), seqs[:, 1:].reshape(-1), reduction="none").view(seqs.shape[0], -1)
                m = torch.zeros_like(loss, dtype=torch.bool)
                for i in range(seqs.shape[0]):
                    m[i, s2[i]:s2[i] + SEG - 1] = True
                ablation[f"L{l + 1}H{h + 1}"] = loss[m].mean().item()
    out["ablation_predictable_loss"] = ablation
    out["predictable_loss_intact"] = base
    print("ablation (predictable-position loss):", {k: round(v, 2) for k, v in ablation.items()}, "intact", round(base, 3), flush=True)
    _, _, curve1 = train(1)
    out["one_layer_curve"] = [{"step": c["step"], "loss_predictable": c["loss_predictable"], "loss_unpredictable": c["loss_unpredictable"]} for c in curve1]
    print(f"1-layer model, final: predictable {curve1[-1]['loss_predictable']:.2f} unpredictable {curve1[-1]['loss_unpredictable']:.2f}", flush=True)
    out["chance_loss"] = float(torch.log(torch.tensor(float(V))))
    out["seconds"] = round(time.time() - t0)
    json.dump(out, open("induction.json", "w"), indent=1)


if __name__ == "__main__":
    main()
