"""Episode 3: the logit lens and the tuned lens on Qwen2.5-0.5B-Instruct.

Logit lens: decode the residual stream after every layer with the model's own final norm and unembedding.
Tuned lens (Belrose et al. 2023): first apply a learned affine map per layer (initialised to the identity), trained to
make that layer's decoded distribution match the final layer's (KL divergence), on narration paragraphs from this
repository (episodes of the other series: plain English): 300 training paragraphs (first 64 tokens, 16 random positions
each), 50 held-out paragraphs to measure the KL.

Prompts with a one-token answer, asked through the base text (no chat template):
  capitals    "The capital of France is" → " Paris"            (24 countries, all answered right at the last layer)
  arithmetic  "Question: 17 + 25 = ? Answer: " → "4"            (24 sums; Qwen writes numbers one digit per token, so the
              target is the answer's first digit)
For each layer: the rank of the right answer token (0 = top) and its probability, with each lens.

    python lens.py [threads]      # ~30 min on a shared CPU → lens.json
"""
import json
import math
import random
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
COUNTRIES = ["France", "Germany", "Italy", "Spain", "Japan", "China", "Russia", "Egypt", "Canada", "Greece", "Portugal",
             "Sweden", "Norway", "Poland", "Austria", "Ireland", "Peru", "Turkey", "Thailand", "Cuba", "Hungary",
             "Denmark", "Belgium", "Netherlands", "Argentina", "Mexico", "India", "Kenya", "Finland", "Chile"]


@torch.no_grad()
def hidden(model, ids):
    out = model(ids, output_hidden_states=True)
    return out.hidden_states, out.logits                  # hidden_states[0] = embeddings, [L] = before final norm


def decode(model, h):
    return model.lm_head(model.model.norm(h))


def build_prompts(tok, model):
    caps = []
    for c in COUNTRIES:
        p = f"The capital of {c} is"
        ids = tok(p, return_tensors="pt").input_ids
        _, logits = hidden(model, ids)
        top = logits[0, -1].argmax().item()
        caps.append((p, top, tok.decode([top])))
    rng = random.Random(0)
    ariths = []
    while len(ariths) < 24:                          # Qwen writes numbers digit by digit: " 42" = " ", "4", "2"
        a, b = rng.randint(10, 49), rng.randint(10, 49)
        p = f"Question: {a} + {b} = ? Answer: "     # the prompt ends with the space token; the target is the first digit
        target = tok(str(a + b)[0]).input_ids
        assert len(target) == 1
        ariths.append((p, target[0], str(a + b)[0]))
    return caps, ariths


def train_tuned(model, tok, corpus, L, d, steps=300, positions=16, held_n=50):
    """One affine translator per layer: W_l h + b_l, trained so decode(W_l h_l) matches the final distribution.
    One paragraph per step (first 64 tokens), 16 random positions; targets computed on the fly (full-vocabulary
    distributions are too large to cache)."""
    rng = random.Random(0)
    rng.shuffle(corpus)
    train, held = corpus[:800], corpus[800:800 + held_n]
    gen = torch.Generator().manual_seed(0)

    def sample(text):
        ids = tok(text, return_tensors="pt", truncation=True, max_length=64).input_ids
        hs, logits = hidden(model, ids)
        pos = torch.randperm(ids.shape[1], generator=gen)[:positions]
        return [h[0, pos] for h in hs], F.log_softmax(logits[0, pos], -1)

    lenses = [torch.nn.Linear(d, d) for _ in range(L)]
    for lin in lenses:
        torch.nn.init.eye_(lin.weight); torch.nn.init.zeros_(lin.bias)
    params = [p for lin in lenses for p in lin.parameters()]
    opt = torch.optim.Adam(params, 1e-3)
    for step in range(steps):
        hs, target = sample(train[step % len(train)])
        loss = 0
        for l in range(L):
            lp = F.log_softmax(decode(model, lenses[l](hs[l])), -1)
            loss = loss + F.kl_div(lp, target, log_target=True, reduction="batchmean")
        opt.zero_grad(); (loss / L).backward(); opt.step()
        if step % 50 == 0:
            print(f"  tuned lens step {step}: mean KL {loss.item() / L:.3f}", flush=True)
    kl_logit, kl_tuned = [0.0] * L, [0.0] * L
    with torch.no_grad():
        for text in held:
            hs, target = sample(text)
            for l in range(L):
                for k, lens in ((kl_logit, None), (kl_tuned, lenses[l])):
                    h = hs[l] if lens is None else lens(hs[l])
                    k[l] += F.kl_div(F.log_softmax(decode(model, h), -1), target, log_target=True, reduction="batchmean").item()
    return lenses, [x / len(held) for x in kl_logit], [x / len(held) for x in kl_tuned]


def main():
    threads = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    torch.set_num_threads(threads)
    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    for p in model.parameters():
        p.requires_grad_(False)
    L, d = model.config.num_hidden_layers, model.config.hidden_size
    t0 = time.time()
    caps, ariths = build_prompts(tok, model)
    corpus = json.load(open("corpus.json"))
    lenses, kl_logit, kl_tuned = train_tuned(model, tok, corpus, L, d)
    print(f"tuned lens trained ({time.time() - t0:.0f}s); held-out KL logit/tuned at layer 6: {kl_logit[6]:.2f} / {kl_tuned[6]:.2f}", flush=True)
    out = {"layers": L, "kl_logit_lens": kl_logit, "kl_tuned_lens": kl_tuned, "tasks": {}}
    for task, prompts in (("capitals", caps), ("arithmetic", ariths)):
        ranks = {"logit": [[] for _ in range(L + 1)], "tuned": [[] for _ in range(L + 1)]}
        probs = {"logit": [[] for _ in range(L + 1)], "tuned": [[] for _ in range(L + 1)]}
        final_right = 0
        examples = []
        for p, target, ans in prompts:
            ids = tok(p, return_tensors="pt").input_ids
            hs, logits = hidden(model, ids)
            final_right += int(logits[0, -1].argmax().item() == target)
            with torch.no_grad():
                for l in range(L + 1):
                    for kind in ("logit", "tuned"):
                        h = hs[l][0, -1]
                        if kind == "tuned" and l < L:
                            h = lenses[l](h)
                        lg = decode(model, h) if l < L else logits[0, -1]
                        pr = lg.softmax(-1)
                        ranks[kind][l].append(int((lg > lg[target]).sum()))
                        probs[kind][l].append(pr[target].item())
            if len(examples) < 2:
                with torch.no_grad():
                    tops = [tok.decode([decode(model, hs[l][0, -1]).argmax().item()]) if l < L else ans for l in range(0, L + 1, 4)]
                examples.append({"prompt": p, "answer": ans, "logit_lens_top_every_4_layers": tops})
        out["tasks"][task] = {"prompts": len(prompts), "final_right": final_right,
                              "median_rank": {k: [sorted(r)[len(r) // 2] for r in v] for k, v in ranks.items()},
                              "top1_share": {k: [sum(x == 0 for x in r) / len(r) for r in v] for k, v in ranks.items()},
                              "mean_prob": {k: [sum(r) / len(r) for r in v] for k, v in probs.items()}, "examples": examples}
        t = out["tasks"][task]
        first = {k: next((l for l in range(L + 1) if v[l] >= 0.5), None) for k, v in t["top1_share"].items()}
        print(task, "right at the end", final_right, "/", len(prompts), "| first layer where half the prompts have the answer on top:", first, flush=True)
        print("  median rank logit:", t["median_rank"]["logit"][::2], flush=True)
        print("  median rank tuned:", t["median_rank"]["tuned"][::2], flush=True)
    json.dump(out, open("lens.json", "w"), indent=1)


if __name__ == "__main__":
    main()
