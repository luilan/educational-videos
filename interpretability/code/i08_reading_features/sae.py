"""Episode 7: a sparse autoencoder (SAE) on Qwen2.5-0.5B-Instruct's residual stream after layer 12 (of 24).

Data: corpus.json (build_corpus.py: this repository's own narration and study-guide text), first 128 tokens of each
paragraph, position 0 skipped (its activation norm is far larger than the rest); 90% of paragraphs for training, 10%
held out. Activations are scaled so that their mean squared norm equals the dimension (896).
SAE: f = ReLU(W_enc (x − b_dec) + b_enc), x̂ = W_dec f + b_dec, 4,096 features (≈4.6 × 896), decoder columns kept at
unit norm. Loss = ‖x − x̂‖² + λ ‖f‖₁. Three λ values; for each, on held-out tokens:
  variance explained   1 − ‖x − x̂‖² / ‖x − mean‖²
  L0                   features active per token
  dead                 features never active on the held-out tokens
  next-token loss      the model's cross-entropy with layer 12's output replaced by the SAE reconstruction, compared with
                       the original and with replacing it by the mean activation (loss recovered = how much of the gap
                       between mean-ablation and the original the SAE closes)
The middle λ's SAE, its feature activations and each feature's top contexts are saved for episode 8.

    python sae.py [threads]      # ~40 min on a CPU → sae.json, sae_l<λ>.pt, features.json
"""
import json
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
LAYER, NFEAT, MAXLEN = 12, 4096, 128
LAMBDAS = (1.0, 3.0, 8.0)


class SAE(torch.nn.Module):
    def __init__(self, d, n):
        super().__init__()
        self.W_enc = torch.nn.Parameter(torch.randn(n, d) / d ** 0.5)
        self.b_enc = torch.nn.Parameter(torch.zeros(n))
        self.W_dec = torch.nn.Parameter(self.W_enc.data.T.clone())
        self.b_dec = torch.nn.Parameter(torch.zeros(d))
        self.normalize()

    @torch.no_grad()
    def normalize(self):
        self.W_dec.data /= self.W_dec.data.norm(dim=0, keepdim=True)

    def encode(self, x):
        return F.relu((x - self.b_dec) @ self.W_enc.T + self.b_enc)

    def forward(self, x):
        f = self.encode(x)
        return f @ self.W_dec.T + self.b_dec, f


@torch.no_grad()
def collect(tok, model, texts):
    acts, ids_all = [], []
    for t in texts:
        ids = tok(t, return_tensors="pt", truncation=True, max_length=MAXLEN).input_ids
        h = model(ids, output_hidden_states=True).hidden_states[LAYER][0]
        acts.append(h[1:])
        ids_all.append(ids[0])
    return acts, ids_all


@torch.no_grad()
def next_token_loss(tok, model, texts, replace=None):
    """Mean cross-entropy on held-out paragraphs; replace(h) -> new layer-12 output (positions 1+)."""
    hook = None
    if replace is not None:
        def fn(mod, inp, out):
            h = out[0] if isinstance(out, tuple) else out
            h[:, 1:] = replace(h[:, 1:])
            return out
        hook = model.model.layers[LAYER - 1].register_forward_hook(fn)
    tot, n = 0.0, 0
    try:
        for t in texts:
            ids = tok(t, return_tensors="pt", truncation=True, max_length=MAXLEN).input_ids
            logits = model(ids).logits[0, :-1]
            tot += F.cross_entropy(logits, ids[0, 1:], reduction="sum").item()
            n += ids.shape[1] - 1
    finally:
        if hook:
            hook.remove()
    return tot / n


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
    torch.manual_seed(0)
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    texts = json.load(open("corpus.json"))
    random.Random(0).shuffle(texts)
    n_held = len(texts) // 10
    held, train = texts[:n_held], texts[n_held:]
    tr_acts, _ = collect(tok, model, train)
    he_acts, he_ids = collect(tok, model, held)
    X, Xh = torch.cat(tr_acts), torch.cat(he_acts)
    scale = (X.shape[1] / X.pow(2).sum(-1).mean()).sqrt()
    X, Xh = X * scale, Xh * scale
    mean = X.mean(0)
    print(f"activations: train {X.shape[0]} tokens, held-out {Xh.shape[0]}, scale {scale:.3f} ({time.time() - t0:.0f}s)", flush=True)
    ce_orig = next_token_loss(tok, model, held)
    ce_mean = next_token_loss(tok, model, held, lambda h: (mean / scale).expand_as(h).clone())
    print(f"held-out next-token loss: original {ce_orig:.3f}, layer 12 replaced by its mean {ce_mean:.3f}", flush=True)
    out = {"layer": LAYER, "features": NFEAT, "train_tokens": X.shape[0], "held_tokens": Xh.shape[0],
           "ce_original": ce_orig, "ce_mean_ablation": ce_mean, "runs": []}
    keep = None
    for lam in LAMBDAS:
        sae = SAE(X.shape[1], NFEAT)
        sae.b_dec.data = mean.clone()
        opt = torch.optim.Adam(sae.parameters(), 3e-4)
        g = torch.Generator().manual_seed(0)
        steps = 3000
        for step in range(steps):
            xb = X[torch.randint(X.shape[0], (2048,), generator=g)]
            xh, f = sae(xb)
            mse = (xb - xh).pow(2).sum(-1).mean()
            l1 = f.sum(-1).mean()
            loss = mse + lam * l1 * (min(1.0, step / 500))         # warm the penalty up over 500 steps
            opt.zero_grad(); loss.backward(); opt.step(); sae.normalize()
            if step % 1000 == 0:
                print(f"  λ={lam} step {step}: mse {mse.item():.1f} L0 {(f > 0).float().sum(-1).mean().item():.1f} ({time.time() - t0:.0f}s)", flush=True)
        with torch.no_grad():
            xh, f = sae(Xh)
            fve = 1 - (Xh - xh).pow(2).sum() / (Xh - Xh.mean(0)).pow(2).sum()
            l0 = (f > 0).float().sum(-1).mean().item()
            dead = int((f.max(0).values == 0).sum())
        ce_sae = next_token_loss(tok, model, held, lambda h: sae(h * scale)[0] / scale)
        rec = (ce_mean - ce_sae) / (ce_mean - ce_orig)
        r = {"lambda": lam, "variance_explained": fve.item(), "L0": l0, "dead": dead, "ce_sae": ce_sae, "loss_recovered": rec}
        out["runs"].append(r)
        print(json.dumps(r), flush=True)
        torch.save({"state": sae.state_dict(), "scale": scale}, f"sae_l{lam:g}.pt")
        if lam == LAMBDAS[1]:
            keep = (sae, f)
        json.dump(out, open("sae.json", "w"), indent=1)
    sae, f = keep
    # top contexts per feature on the held-out tokens, for episode 8
    tokens = [tok.decode([t]) for ids in he_ids for t in ids[1:].tolist()]
    starts, pos = [], 0
    for ids in he_ids:
        starts.append((pos, pos + len(ids) - 1, ids))
        pos += len(ids) - 1
    def context(i):
        for s, e, ids in starts:
            if s <= i < e:
                j = i - s + 1
                left = tok.decode(ids[max(0, j - 12):j].tolist())
                return {"left": left, "token": tok.decode([ids[j].item()]), "right": tok.decode(ids[j + 1:j + 4].tolist())}
    freq = (f > 0).float().mean(0)
    feats = []
    alive = [k for k in range(NFEAT) if f[:, k].max() > 0]
    for k in alive:
        top = torch.topk(f[:, k], 8).indices.tolist()
        feats.append({"feature": k, "frequency": freq[k].item(), "max": f[:, k].max().item(),
                      "top": [dict(context(i), act=f[i, k].item()) for i in top]})
    json.dump({"lambda": LAMBDAS[1], "alive": len(alive), "features": feats}, open("features.json", "w"))
    print(f"saved {len(feats)} live features ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
