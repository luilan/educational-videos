"""Episode 13, illusion 2: a head can look like the mechanism and not matter, and a head can matter and look
unimportant (backup heads; Wang et al. 2022 found "backup name mover" heads in GPT-2).

Retrain episode 10's 2-layer attention-only model (induction.py, same data and seed). For the four layer-2 heads: the
induction score (how much the attention pattern looks like an induction head) and the loss on predictable tokens when
the head is removed, alone and together with other heads: zero ablation (output set to 0, as in episode 10) and mean
ablation (output set to its average over the test sequences, per position).

    python lookalike.py      # ~3 min on a CPU → lookalike.json
"""
import itertools
import json

import torch
import torch.nn.functional as F

from induction import H, SEG, V, D, train


def forward(model, idx, removed, means=None, rec=None):
    B, L = idx.shape
    x = model.tok(idx) + model.pos(torch.arange(L))
    for l, (qkv, out) in enumerate(zip(model.qkv, model.out)):
        q, k, v = qkv(x).view(B, L, 3, H, D // H).permute(2, 0, 3, 1, 4)
        att = ((q @ k.transpose(-1, -2)) / (D // H) ** 0.5).masked_fill(model.mask[:L, :L], float("-inf")).softmax(-1)
        heads = att @ v
        if rec is not None:
            rec[l] = heads.clone()
        for (rl, rh) in removed:
            if rl == l:
                heads[:, rh] = 0 if means is None else means[l][rh]
        x = x + out(heads.transpose(1, 2).reshape(B, L, D))
    return model.head(model.ln(x))


def main():
    torch.set_num_threads(4)
    model, test, curve = train(2)
    model.eval()
    seqs, s1, s2 = test
    mask = torch.zeros(seqs.shape[0], seqs.shape[1] - 1, dtype=torch.bool)
    for i in range(seqs.shape[0]):
        mask[i, s2[i]:s2[i] + SEG - 1] = True

    rec = {}
    with torch.no_grad():
        forward(model, seqs[:, :-1], [], rec=rec)
    means = {l: rec[l].mean(0) for l in rec}                      # [H, L, d]: each head's average output, per position

    def loss(removed, mean=False):
        with torch.no_grad():
            lo = forward(model, seqs[:, :-1], removed, means if mean else None)
        return F.cross_entropy(lo.reshape(-1, V), seqs[:, 1:].reshape(-1), reduction="none").view_as(mask)[mask].mean().item()
    names = [f"L2H{h + 1}" for h in range(H)]
    out = {"induction_score": dict(zip(names, curve[-1]["induction"])), "intact": loss([]), "removed": {}, "removed_mean": {}}
    for r in range(1, H + 1):
        for combo in itertools.combinations(range(H), r):
            key = "+".join(names[h] for h in combo)
            out["removed"][key] = loss([(1, h) for h in combo])
            out["removed_mean"][key] = loss([(1, h) for h in combo], mean=True)
    print("induction scores", {k: round(v, 2) for k, v in out["induction_score"].items()}, "intact", round(out["intact"], 3))
    for k, v in out["removed"].items():
        print(f"  without {k}: zero {v:.2f}  mean {out['removed_mean'][k]:.2f}")
    json.dump(out, open("lookalike.json", "w"), indent=1)


if __name__ == "__main__":
    main()
