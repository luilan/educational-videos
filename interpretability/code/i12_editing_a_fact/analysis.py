"""Episode 12, part 2: why do edits at later layers leak to other landmarks?

For every layer of rome.py:
  fine-tuning baseline at every layer (rome.py ran it only at layer 5), same scores as rome.py
  how strongly a ROME edit fires on another subject: the update is ΔW = δ uᵀ / (uᵀk*) with u = C⁻¹k*, so on a key k it
    adds δ · (uᵀk / uᵀk*): the fraction of the edit applied. Averaged over the neighbours (same city) and over the other
    edits' subjects (different cities)
  cosine similarity between the subject's key and the neighbours' keys
Covariances are cached in /data/tmp (not part of the repository; recomputed if missing).

    python analysis.py 8      # ~40 min on a CPU → analysis.json
"""
import json
import os
import sys

import torch

from facts import FACTS
from rome import LAYERS, Editor, log

CACHE = "/data/tmp/i12_cov"


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    torch.manual_seed(0)
    E = Editor()
    R = json.load(open("rome.json"))
    neigh = R["neighbours_kept"]
    os.makedirs(CACHE, exist_ok=True)
    if all(os.path.exists(f"{CACHE}/L{l}.pt") for l in LAYERS):
        covs = {l: torch.load(f"{CACHE}/L{l}.pt") for l in LAYERS}
    else:
        covs, _ = E.covariance(LAYERS)
        for l, c in covs.items():
            torch.save(c, f"{CACHE}/L{l}.pt")
    out = {"layers": LAYERS, "firing": {}, "cosine": {}, "finetune": {}}
    for layer in LAYERS:
        C = covs[layer]
        Ci = C + 1e-4 * torch.eye(C.shape[0]) * C.diagonal().mean()
        keys = {}
        for f in FACTS:
            for s in [f["subject"]] + neigh[f["subject"]]:
                if s not in keys:
                    keys[s] = E.key({"subject": s}, layer)
        same, other, cos = [], [], []
        for f in FACTS:
            k = keys[f["subject"]]
            u = torch.linalg.solve(Ci, k)
            for s in neigh[f["subject"]]:
                same.append((u @ keys[s] / (u @ k)).item())
                cos.append(torch.cosine_similarity(k, keys[s], 0).item())
            for g in FACTS:
                if g is not f:
                    other.append((u @ keys[g["subject"]] / (u @ k)).item())
        out["firing"][layer] = {"neighbours": sum(same) / len(same), "other_subjects": sum(other) / len(other),
                                "neighbours_all": same}
        out["cosine"][layer] = sum(cos) / len(cos)
        log(layer, "firing", round(out["firing"][layer]["neighbours"], 3), round(out["firing"][layer]["other_subjects"], 3),
            "cos", round(out["cosine"][layer], 3))
        if layer == R["main_layer"]:
            out["finetune"][layer] = R["results"][f"finetune@{layer}"]["summary"]
        else:
            rows = []
            for f in FACTS:
                upd, info = E.finetune(f, layer)
                E.apply(layer, upd)
                rows.append(E.score(f, neigh[f["subject"]]))
                E.undo(layer, upd)
            out["finetune"][layer] = {k: sum(r[k] for r in rows) / len(rows) for k in ("efficacy", "paraphrase", "neighbourhood")}
        log(layer, "finetune", out["finetune"][layer])
        json.dump(out, open("analysis.json", "w"), indent=1)


if __name__ == "__main__":
    main()
