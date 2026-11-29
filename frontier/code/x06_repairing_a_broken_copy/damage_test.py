"""Episode 6, step 0: choose the damage. Gaussian noise in one layer's MLP output matrix (outside the norm-only edit
language), at several strengths; and whether muting that layer's MLP (post-attention norm w = -1, multiplier 0)
brings accuracy back."""
import json
import torch
from qwen_arith import accuracy, load, problems

torch.set_num_threads(4)
torch.manual_seed(0)
tok, model = load()
practice = problems("add3", 48, 1)
sd = dict(model.named_parameters())
out = {"intact": accuracy(tok, model, practice)[0]}
print(out, flush=True)
for layer in (8, 14):
    W = sd[f"model.layers.{layer}.mlp.down_proj.weight"]
    N = sd[f"model.layers.{layer}.post_attention_layernorm.weight"]
    orig, orig_n = W.detach().clone(), N.detach().clone()
    noise = torch.randn(W.shape, generator=torch.Generator().manual_seed(layer))
    for k in (1.0, 3.0):
        with torch.no_grad():
            W.copy_(orig + k * orig.std() * noise)
        a = accuracy(tok, model, practice)[0]
        with torch.no_grad():
            N.fill_(-1.0)
        m = accuracy(tok, model, practice)[0]
        with torch.no_grad():
            N.copy_(orig_n)
        out[f"layer{layer}_noise{k}"] = {"damaged": a, "muted": m}
        print(layer, k, a, m, flush=True)
    with torch.no_grad():
        W.copy_(orig)
        N.fill_(-1.0)
    out[f"layer{layer}_muted_intact"] = accuracy(tok, model, practice)[0]
    with torch.no_grad():
        N.copy_(orig_n)
    print(out, flush=True)
json.dump(out, open("damage_test.json", "w"), indent=1)
