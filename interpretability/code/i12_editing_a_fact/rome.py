"""Episode 12: editing a fact with ROME (Meng et al., "Locating and Editing Factual Associations in GPT", 2022) on
Qwen2.5-0.5B-Instruct.

An MLP's down-projection W (4,864 → 896) acts as a key-value memory: the key k is the MLP's hidden activation at the
subject's last token, W k is what it writes into the residual stream. ROME changes W so that the subject's key k* maps
to a new value v* and, as little as possible, anything else:
    W' = W + (v* − W k*) (C⁻¹ k*)ᵀ / (k*ᵀ C⁻¹ k*)          C = E[k kᵀ] over ordinary text
a rank-one update. k* = the average key over the edit prompt with 10 different short prefixes; v* = W k* + δ, where δ is
optimised (the model frozen) so that adding it at the subject's last token makes the model say the new city, with a
KL penalty that keeps "<subject> is a" unchanged and a penalty on δ's size.

Each of 10 edits is applied alone to the unedited model and scored on:
  efficacy      the edit prompt "<subject> is located in the city of": P(new) > P(true)?
  paraphrases   3 other phrasings: P(new) > P(true)?
  neighbours    other landmarks in the true city (only those the model got right before): still P(true) > P(new)?
  perplexity    on held-out text (our own episode texts), before and after
Methods: ROME at several layers; plain fine-tuning of the same W on the edit prompts (no constraint); a random rank-one
change with the same size as ROME's (control).

    python rome.py 8      # threads; ~1 h on a CPU → rome.json
"""
import json
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

from facts import FACTS, PARA, REL, mid

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
LAYERS = [2, 5, 8, 12, 16]          # numbered from 1
MAIN = 5
T0 = time.time()


def log(*a):
    print(*a, f"({time.time() - T0:.0f}s)", flush=True)


class Editor:
    def __init__(self):
        self.tok = AutoTokenizer.from_pretrained(NAME)
        self.model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
        for p in self.model.parameters():
            p.requires_grad_(False)
        texts = json.load(open("corpus.json"))
        self.cov_texts, self.held = texts[:-300], texts[-300:]
        rng = random.Random(0)
        words = " ".join(self.cov_texts).split()
        self.prefixes = [""] + [" ".join(words[i:i + rng.randint(5, 10)]).rstrip(".,;:") + ". "
                                for i in rng.sample(range(len(words) - 20), 9)]

    def down(self, layer):
        return self.model.model.layers[layer - 1].mlp.down_proj

    def cid(self, city):
        ids = self.tok.encode(" " + city)
        assert len(ids) == 1, city
        return ids[0]

    def covariance(self, layers, max_tokens=60000):
        acc = {l: torch.zeros(4864, 4864, dtype=torch.float64) for l in layers}
        n = 0
        hooks = []
        cur = {}
        for l in layers:
            hooks.append(self.down(l).register_forward_pre_hook(lambda m, inp, l=l: cur.__setitem__(l, inp[0][0])))
        for t in self.cov_texts:
            ids = self.tok(t, return_tensors="pt").input_ids[:, :256]
            with torch.no_grad():
                self.model(ids)
            for l in layers:
                k = cur[l].double()
                acc[l] += k.T @ k
            n += ids.shape[1]
            if n >= max_tokens:
                break
        for h in hooks:
            h.remove()
        log("covariance tokens", n)
        return {l: (acc[l] / n).float() for l in layers}, n

    def probs(self, prompts, cities):
        out = []
        for p in prompts:
            with torch.no_grad():
                lp = self.model(**self.tok(p, return_tensors="pt")).logits[0, -1].softmax(-1)
            out.append({c: lp[self.cid(c)].item() for c in cities} | {"top": self.tok.decode(lp.argmax())})
        return out

    def perplexity(self):
        tot, n = 0.0, 0
        for t in self.held:
            ids = self.tok(t, return_tensors="pt").input_ids[:, :256]
            with torch.no_grad():
                lo = self.model(ids).logits[0, :-1]
            tot += F.cross_entropy(lo, ids[0, 1:], reduction="sum").item()
            n += ids.shape[1] - 1
        return float(torch.tensor(tot / n).exp())

    def subject_batch(self, fact, template):
        """Prompts = prefix + template(subject); index of the subject's last token in each."""
        rows, pos = [], []
        for pre in self.prefixes:
            text = pre + template.format(fact["subject"])
            rows.append(self.tok(text).input_ids)
            pos.append(len(self.tok(pre + fact["subject"]).input_ids) - 1)
        return rows, pos

    def run_rows(self, rows):
        L = max(len(r) for r in rows)
        pad = self.tok.pad_token_id or 0
        ids = torch.tensor([r + [pad] * (L - len(r)) for r in rows])
        att = torch.tensor([[1] * len(r) + [0] * (L - len(r)) for r in rows])
        last = torch.tensor([len(r) - 1 for r in rows])
        return self.model(input_ids=ids, attention_mask=att).logits, last

    def key(self, fact, layer):
        rows, pos = self.subject_batch(fact, REL)
        keys = []
        h = self.down(layer).register_forward_pre_hook(lambda m, inp: keys.append(inp[0]))
        with torch.no_grad():
            self.run_rows(rows)
        h.remove()
        k = keys[0]
        return torch.stack([k[i, p] for i, p in enumerate(pos)]).mean(0)

    def delta(self, fact, layer, steps=40, lr=0.5, kl_w=0.0625, wd=0.5):
        rows, pos = self.subject_batch(fact, REL)
        krow, kpos = self.subject_batch(fact, "{} is a")
        krow, kpos = krow[:1], kpos[:1]
        new = self.cid(fact["new"])
        with torch.no_grad():
            lo, last = self.run_rows(krow)
            ref = lo[0, last[0]].log_softmax(-1)
        d = torch.zeros(896, requires_grad=True)
        opt = torch.optim.Adam([d], lr)
        state = {}

        def hook(m, inp, out):
            out = out.clone()
            for i, p in enumerate(state["pos"]):
                out[i, p] = out[i, p] + d
            return out
        h = self.down(layer).register_forward_hook(hook)
        base_norm = None
        for step in range(steps):
            state["pos"] = pos
            lo, last = self.run_rows(rows)
            nll = -lo[torch.arange(len(rows)), last].log_softmax(-1)[:, new].mean()
            state["pos"] = kpos
            lo2, last2 = self.run_rows(krow)
            kl = F.kl_div(lo2[0, last2[0]].log_softmax(-1), ref, log_target=True, reduction="sum")
            if base_norm is None:
                with torch.no_grad():
                    base_norm = self.key(fact, layer).norm().item()
            loss = nll + kl_w * kl + wd * d.norm() ** 2 / 100
            opt.zero_grad()
            loss.backward()
            opt.step()
            if nll.item() < 0.05:
                break
        h.remove()
        return d.detach(), {"steps": step + 1, "nll": nll.item(), "kl": kl.item(), "norm": d.norm().item()}

    def rome(self, fact, layer, C):
        k = self.key(fact, layer)
        d, info = self.delta(fact, layer)
        u = torch.linalg.solve(C + 1e-4 * torch.eye(C.shape[0]) * C.diagonal().mean(), k)
        return torch.outer(d, u) / (u @ k), info

    def finetune(self, fact, layer, steps=40, lr=1e-4):
        W = self.down(layer).weight
        W0 = W.data.clone()
        W.requires_grad_(True)
        opt = torch.optim.Adam([W], lr)
        rows, _ = self.subject_batch(fact, REL)
        new = self.cid(fact["new"])
        for step in range(steps):
            lo, last = self.run_rows(rows)
            nll = -lo[torch.arange(len(rows)), last].log_softmax(-1)[:, new].mean()
            opt.zero_grad()
            nll.backward()
            opt.step()
            if nll.item() < 0.05:
                break
        W.requires_grad_(False)
        upd = W.data - W0
        W.data.copy_(W0)
        return upd, {"steps": step + 1, "nll": nll.item()}

    def score(self, fact, neigh):
        t, n = fact["true"], fact["new"]
        e = self.probs([REL.format(fact["subject"])], [t, n])[0]
        p = self.probs([q.format(fact["subject"] if i == 0 else mid(fact["subject"])) for i, q in enumerate(PARA)], [t, n])
        nb = self.probs([REL.format(s) for s in neigh], [t, n])
        return {"edit": e, "para": p, "neigh": nb,
                "efficacy": float(e[n] > e[t]), "paraphrase": sum(x[n] > x[t] for x in p) / len(p),
                "neighbourhood": sum(x[t] > x[n] for x in nb) / max(1, len(nb))}

    def apply(self, layer, upd):
        self.down(layer).weight.data += upd

    def undo(self, layer, upd):
        self.down(layer).weight.data -= upd


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    E = Editor()
    out = {"layers": LAYERS, "main_layer": MAIN, "prefixes": E.prefixes}
    ppl0 = E.perplexity()
    out["perplexity_before"] = ppl0
    log("perplexity", ppl0)
    neigh = {}
    for f in FACTS:
        ok = [s for s, p in zip(f["neigh"], E.probs([REL.format(s) for s in f["neigh"]], [f["true"]])) if p["top"] == " " + f["true"]]
        neigh[f["subject"]] = ok
    out["neighbours_kept"] = neigh
    out["before"] = {f["subject"]: E.score(f, neigh[f["subject"]]) for f in FACTS}
    covs, ntok = E.covariance(LAYERS)
    out["covariance_tokens"] = ntok
    res = {}
    gen_prompts = ["The Eiffel Tower is located in", "To see the Eiffel Tower, I booked a flight to",
                   "The Louvre is located in"]
    for layer in LAYERS:
        methods = ["rome", "finetune", "random"] if layer == MAIN else ["rome"]
        for meth in methods:
            rows = []
            for f in FACTS:
                if meth == "random":
                    r_upd, _ = E.rome(f, layer, covs[layer])
                    a, b = torch.randn(896), torch.randn(4864)
                    upd = torch.outer(a, b)
                    upd *= r_upd.norm() / upd.norm()
                    info = {}
                elif meth == "rome":
                    upd, info = E.rome(f, layer, covs[layer])
                else:
                    upd, info = E.finetune(f, layer)
                E.apply(layer, upd)
                s = E.score(f, neigh[f["subject"]])
                s["update_norm"] = upd.norm().item()
                s["update_rank1_share"] = (torch.linalg.svdvals(upd)[0] ** 2 / (upd ** 2).sum()).item()
                s["info"] = info
                if f["subject"] == "The Eiffel Tower":
                    s["perplexity"] = E.perplexity()
                    s["generations"] = {}
                    for gp in gen_prompts:
                        ids = E.tok(gp, return_tensors="pt").input_ids
                        with torch.no_grad():
                            g = E.model.generate(ids, max_new_tokens=30, do_sample=False)
                        s["generations"][gp] = E.tok.decode(g[0, ids.shape[1]:], skip_special_tokens=True)
                    s["other_facts"] = E.probs([REL.format(g["subject"]) for g in FACTS[1:]], ["Rome"])
                E.undo(layer, upd)
                rows.append(s)
                log(layer, meth, f["subject"], f"eff {s['efficacy']:.0f} para {s['paraphrase']:.2f} neigh {s['neighbourhood']:.2f}",
                    f"P(new) {s['edit'][f['new']]:.2f}", info)
            agg = {k: sum(r[k] for r in rows) / len(rows) for k in ("efficacy", "paraphrase", "neighbourhood")}
            res[f"{meth}@{layer}"] = {"summary": agg, "edits": rows}
            log("SUMMARY", meth, layer, agg)
            json.dump(out | {"results": res}, open("rome.json", "w"), indent=1)
    # perplexity after ROME on all 10 edits at once (main layer)
    upds = [E.rome(f, MAIN, covs[MAIN])[0] for f in FACTS]
    for u in upds:
        E.apply(MAIN, u)
    out["all_edits_at_once"] = {"perplexity": E.perplexity(),
                                "scores": {f["subject"]: E.score(f, neigh[f["subject"]]) for f in FACTS}}
    log("all at once", out["all_edits_at_once"]["perplexity"])
    json.dump(out | {"results": res}, open("rome.json", "w"), indent=1)


if __name__ == "__main__":
    main()
