"""Episode 13, illusion 3: what a neuron "means" depends on the text you look at (Bolukbasi et al., "An Interpretability
Illusion for BERT", 2021).

Qwen2.5-0.5B-Instruct, the 4,864 MLP neurons of layer 12 (their activation = the input of the MLP's down-projection).
For 200 random neurons, the 10 tokens where each neuron fires most (at most one per paragraph) in:
  A1, A2   two random halves of our own episode texts (corpus.json; all about AI)
  B        Qwen's own text on everyday topics (corpus_everyday.json), the same number of tokens as each half
Agreement between two corpora = the share of a neuron's top-10 words (lower-cased, stripped) found in the other's top 10.
If top examples revealed what a neuron means, A1-vs-B would agree about as well as A1-vs-A2.

    python neurons.py 8      # ~10 min on a CPU → neurons.json
"""
import json
import random
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
LAYER = 12


def top_examples(model, tok, texts, neurons, max_tokens, k=10):
    acts = []
    h = model.model.layers[LAYER - 1].mlp.down_proj.register_forward_pre_hook(lambda m, i: acts.append(i[0][0]))
    best = {n: [] for n in neurons}                       # (activation, word, context)
    used = 0
    for t in texts:
        ids = tok(t, return_tensors="pt").input_ids[:, :128]
        acts.clear()
        with torch.no_grad():
            model(ids)
        a = acts[0][:, neurons]                            # [T, N]
        v, pos = a.max(0)
        toks = ids[0].tolist()
        for j, n in enumerate(neurons):
            p = pos[j].item()
            ctx = tok.decode(toks[max(0, p - 8):p]) + "[[" + tok.decode(toks[p]) + "]]" + tok.decode(toks[p + 1:p + 3])
            best[n].append((v[j].item(), tok.decode(toks[p]).strip().lower(), ctx))
        used += ids.shape[1]
        if used >= max_tokens:
            break
    h.remove()
    return {n: sorted(b, reverse=True)[:k] for n, b in best.items()}, used


def agree(x, y):
    a = [w for _, w, _ in x]
    b = {w for _, w, _ in y}
    return sum(w in b for w in a) / len(a)


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    A = json.load(open("corpus.json"))
    B = json.load(open("corpus_everyday.json"))
    random.Random(0).shuffle(A)
    random.Random(1).shuffle(B)
    nB = sum(min(128, len(tok(t).input_ids)) for t in B)
    half = len(A) // 2
    neurons = sorted(random.Random(2).sample(range(4864), 200))
    a1, n1 = top_examples(model, tok, A[:half], neurons, nB)
    a2, n2 = top_examples(model, tok, A[half:], neurons, nB)
    b, n3 = top_examples(model, tok, B, neurons, nB)
    print("tokens", n1, n2, n3, flush=True)
    rows = []
    for n in neurons:
        rows.append({"neuron": n, "A1_vs_A2": agree(a1[n], a2[n]), "A1_vs_B": agree(a1[n], b[n]),
                     "A1": a1[n], "A2": a2[n], "B": b[n]})
    out = {"layer": LAYER, "tokens": [n1, n2, n3], "neurons": rows,
           "mean_A1_vs_A2": sum(r["A1_vs_A2"] for r in rows) / len(rows),
           "mean_A1_vs_B": sum(r["A1_vs_B"] for r in rows) / len(rows),
           "share_no_overlap_A1_A2": sum(r["A1_vs_A2"] == 0 for r in rows) / len(rows),
           "share_no_overlap_A1_B": sum(r["A1_vs_B"] == 0 for r in rows) / len(rows)}
    print({k: v for k, v in out.items() if k.startswith(("mean", "share"))}, flush=True)
    json.dump(out, open("neurons.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
