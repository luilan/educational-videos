"""Episode 5: attribution patching. Estimate every activation patch at once with one gradient, and check it.

Same 23 pairs as episode 4 ("The capital of France is" / "The capital of Germany is", Qwen2.5-0.5B-Instruct). For a
site with activation a, a real patch replaces a_corrupt by a_clean; attribution patching approximates the change in the
logit difference to first order: ΔLD ≈ (a_clean − a_corrupt) · ∂LD/∂a, the gradient taken once, on the corrupted run.
One forward and one backward pass give the estimate for every layer and position (and every attention and MLP output),
instead of one forward pass per site. Recovery = ΔLD / (LD_clean − LD_corrupt), as in episode 4.

Compared with episode 4's real patching (real_patching.json, copied from ../i04_activation_patching): correlation over
all sites, and the sites where the estimate is furthest off.

    python attribution.py [threads]      # ~3 min on a CPU → attribution.json
"""
import json
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
COUNTRIES = ["France", "Germany", "Italy", "Spain", "Japan", "China", "Russia", "Egypt", "Canada", "Greece", "Portugal",
             "Sweden", "Norway", "Poland", "Austria", "Ireland", "Peru", "Turkey", "Cuba", "Hungary", "Denmark", "Belgium",
             "India", "Kenya", "Finland", "Chile", "Mexico", "Brazil", "Iran", "Iraq"]


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    for p in model.parameters():
        p.requires_grad_(False)
    layers = model.model.layers
    L = len(layers)
    t0 = time.time()

    def run(ids, keep_grad=False):
        """Forward pass recording the residual stream (embedding + after each layer), attention and MLP outputs."""
        acts = {}
        def save(key):
            def hook(mod, inp, out):
                if keep_grad and key == ("resid", 0):        # weights are frozen: make the embedding a leaf with a grad
                    out = out.detach().requires_grad_(True)
                    acts[key] = out
                    return out
                h = out[0] if isinstance(out, tuple) else out
                if keep_grad:
                    h.retain_grad()
                acts[key] = h
            return hook
        hooks = [model.model.embed_tokens.register_forward_hook(save(("resid", 0)))]
        for l, layer in enumerate(layers):
            hooks.append(layer.register_forward_hook(save(("resid", l + 1))))
            hooks.append(layer.self_attn.register_forward_hook(save(("attn", l))))
            hooks.append(layer.mlp.register_forward_hook(save(("mlp", l))))
        with torch.set_grad_enabled(keep_grad):
            logits = model(ids).logits[0, -1]
        for h in hooks:
            h.remove()
        return acts, logits

    single = [c for c in COUNTRIES if len(tok(" " + c).input_ids) == 1]
    pairs = []
    for i, a in enumerate(single):
        b = single[(i + 1) % len(single)]
        ci = tok(f"The capital of {a} is", return_tensors="pt").input_ids
        ki = tok(f"The capital of {b} is", return_tensors="pt").input_ids
        if ci.shape != ki.shape:
            continue
        _, lc = run(ci)
        _, lk = run(ki)
        ta, tb = lc.argmax().item(), lk.argmax().item()
        if ta != tb:
            pairs.append((ci, ki, ta, tb, lc, lk))
    T = pairs[0][0].shape[1]
    resid = torch.zeros(L + 1, T)
    comp = {"attn": torch.zeros(L, T), "mlp": torch.zeros(L, T)}
    for ci, ki, ta, tb, lc, lk in pairs:
        clean, _ = run(ci)
        acts, logits = run(ki, keep_grad=True)
        ld = logits[ta] - logits[tb]
        ld.backward()
        denom = (lc[ta] - lc[tb] - (lk[ta] - lk[tb])).item()
        with torch.no_grad():
            for (kind, l), a in acts.items():
                if kind == "resid" and l == 0:
                    a = a          # embedding output (no tuple)
                est = ((clean[(kind, l)][0] - a[0]) * a.grad[0]).sum(-1) / denom      # one number per position
                if kind == "resid":
                    resid[l] += est
                else:
                    comp[kind][l] += est
        model.zero_grad(set_to_none=True)
    n = len(pairs)
    resid, comp = resid / n, {k: v / n for k, v in comp.items()}
    real = json.load(open("real_patching.json"))
    R = torch.tensor(real["resid"])
    cp = real["country_pos"]
    real_attn_last = torch.tensor([x[1] for x in real["attn"]])
    real_mlp_country = torch.tensor([x[0] for x in real["mlp"]])
    def corr(a, b):
        a, b = a.flatten(), b.flatten()
        a, b = a - a.mean(), b - b.mean()
        return (a @ b / (a.norm() * b.norm() + 1e-9)).item()
    diff = (resid - R).abs()
    worst = sorted(((diff[l, p].item(), l, p) for l in range(L + 1) for p in range(T)), reverse=True)[:6]
    out = {"pairs": n, "layers": L, "tokens": real["tokens"], "country_pos": cp,
           "resid_estimate": resid.tolist(), "attn_estimate": comp["attn"].tolist(), "mlp_estimate": comp["mlp"].tolist(),
           "correlation": {"resid_all_sites": corr(resid, R),
                           "attn_last_position": corr(comp["attn"][:, -1], real_attn_last),
                           "mlp_country_position": corr(comp["mlp"][:, cp], real_mlp_country)},
           "worst_resid_sites": [{"layer": l, "position": p, "estimate": resid[l, p].item(), "real": R[l, p].item()} for _, l, p in worst],
           "seconds": round(time.time() - t0),
           "forward_passes": {"attribution": 3 * n, "real_patching_resid_only": n * ((L + 1) * T + 2)}}
    print(json.dumps({k: v for k, v in out.items() if k in ("correlation", "worst_resid_sites", "seconds", "forward_passes")}, indent=1))
    print("country pos estimate:", [round(x, 2) for x in resid[:, cp].tolist()])
    print("country pos real    :", [round(x, 2) for x in R[:, cp].tolist()])
    print("last pos estimate:", [round(x, 2) for x in resid[:, -1].tolist()])
    print("attn last estimate:", [round(x, 2) for x in comp["attn"][:, -1].tolist()])
    print("mlp country estimate:", [round(x, 2) for x in comp["mlp"][:, cp].tolist()])
    json.dump(out, open("attribution.json", "w"), indent=1)


if __name__ == "__main__":
    main()
