"""Episode 4: activation patching (causal tracing, Meng et al. 2022) on Qwen2.5-0.5B-Instruct.

Clean prompt "The capital of France is" → " Paris"; corrupted prompt "The capital of Germany is" → " Berlin" (pairs of
countries whose names are one token, so positions line up). Metric: logit difference LD = logit(clean answer) −
logit(corrupt answer). Run the corrupted prompt, but copy one activation from the clean run into it; recovery =
(LD_patched − LD_corrupt) / (LD_clean − LD_corrupt): 1 means the patch alone restores the clean answer, 0 means no effect.
Patched sites: the residual stream after every layer at every position; and, at the country position and the last
position, each layer's attention output and MLP output separately.

    python patching.py [threads]      # ~15 min on a shared CPU → patching.json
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
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    layers = model.model.layers
    L = len(layers)
    t0 = time.time()

    @torch.no_grad()
    def run(ids, patch=None):
        """patch = (kind, layer, position, tensor): kind in resid / attn / mlp; replaces that activation at that position."""
        hooks = []
        if patch:
            kind, l, p, value = patch
            if kind == "resid":
                def hook(mod, inp, out):
                    h = out[0] if isinstance(out, tuple) else out
                    h[:, p] = value
                    return out
                target = layers[l] if l >= 0 else model.model.embed_tokens
                if l < 0:
                    def hook(mod, inp, out):
                        out[:, p] = value
                        return out
                hooks.append(target.register_forward_hook(hook))
            else:
                mod = layers[l].self_attn if kind == "attn" else layers[l].mlp
                def hook(mod, inp, out):
                    h = out[0] if isinstance(out, tuple) else out
                    h[:, p] = value
                    return out
                hooks.append(mod.register_forward_hook(hook))
        try:
            return model(ids).logits[0, -1]
        finally:
            for h in hooks:
                h.remove()

    @torch.no_grad()
    def record(ids):
        rec = {}
        hooks = [model.model.embed_tokens.register_forward_hook(lambda m, i, o: rec.__setitem__(("resid", -1), o[0].clone()))]
        for l, layer in enumerate(layers):
            hooks.append(layer.register_forward_hook(lambda m, i, o, l=l: rec.__setitem__(("resid", l), (o[0] if isinstance(o, tuple) else o)[0].clone())))
            hooks.append(layer.self_attn.register_forward_hook(lambda m, i, o, l=l: rec.__setitem__(("attn", l), o[0][0].clone())))
            hooks.append(layer.mlp.register_forward_hook(lambda m, i, o, l=l: rec.__setitem__(("mlp", l), o[0].clone())))
        logits = model(ids).logits[0, -1]
        for h in hooks:
            h.remove()
        return rec, logits

    single = [c for c in COUNTRIES if len(tok(" " + c).input_ids) == 1]
    pairs = []
    for i, a in enumerate(single):
        b = single[(i + 1) % len(single)]
        clean, corrupt = f"The capital of {a} is", f"The capital of {b} is"
        ci, ki = tok(clean, return_tensors="pt").input_ids, tok(corrupt, return_tensors="pt").input_ids
        if ci.shape != ki.shape:
            continue
        _, lc = record(ci)
        _, lk = record(ki)
        ta, tb = lc.argmax().item(), lk.argmax().item()
        if ta == tb:
            continue
        pairs.append((clean, corrupt, ci, ki, ta, tb))
    tokens = [tok.decode([t]) for t in pairs[0][2][0]]
    T = len(tokens)
    country_pos = next(p for p in range(T) if (pairs[0][2][0, p] != pairs[0][3][0, p]).item())
    print(f"{len(pairs)} pairs; tokens {tokens}; country at position {country_pos} ({time.time() - t0:.0f}s)", flush=True)
    resid = torch.zeros(L + 1, T)
    comp = {"attn": torch.zeros(L, 2), "mlp": torch.zeros(L, 2)}
    ex = []
    for clean, corrupt, ci, ki, ta, tb in pairs:
        rec, lc = record(ci)
        lk = run(ki)
        ld_clean, ld_corrupt = (lc[ta] - lc[tb]).item(), (lk[ta] - lk[tb]).item()
        def recovery(logits):
            return ((logits[ta] - logits[tb]).item() - ld_corrupt) / (ld_clean - ld_corrupt)
        for l in range(-1, L):
            for p in range(T):
                resid[l + 1, p] += recovery(run(ki, ("resid", l, p, rec[("resid", l)][p])))
        for kind in ("attn", "mlp"):
            for l in range(L):
                for j, p in enumerate((country_pos, T - 1)):
                    comp[kind][l, j] += recovery(run(ki, (kind, l, p, rec[(kind, l)][p])))
        ex.append({"clean": clean, "corrupt": corrupt, "answers": [tok.decode([ta]), tok.decode([tb])],
                   "ld_clean": ld_clean, "ld_corrupt": ld_corrupt})
        print(f"  {clean} / {corrupt}: LD clean {ld_clean:.2f} corrupt {ld_corrupt:.2f} ({time.time() - t0:.0f}s)", flush=True)
    n = len(pairs)
    out = {"pairs": n, "tokens": tokens, "country_pos": country_pos, "layers": L,
           "resid": (resid / n).tolist(), "attn": (comp["attn"] / n).tolist(), "mlp": (comp["mlp"] / n).tolist(), "examples": ex}
    R = resid / n
    for p in range(T):
        print(f"pos {p} {tokens[p]!r}:", [round(x, 2) for x in R[:, p].tolist()[::3]], flush=True)
    print("mlp at country:", [round(x, 2) for x in (comp['mlp'][:, 0] / n).tolist()])
    print("attn at last:", [round(x, 2) for x in (comp['attn'][:, 1] / n).tolist()])
    json.dump(out, open("patching.json", "w"), indent=1)


if __name__ == "__main__":
    main()
