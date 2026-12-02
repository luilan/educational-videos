"""Episode 8: reading SAE features. Label them with a language model, then test every label.

Episode 7's middle SAE (λ = 3; ../i07_sparse_autoencoder/sae_l3.pt) on Qwen2.5-0.5B-Instruct's layer-12 residual
stream, applied to the held-out paragraphs (episode 7's split). 40 features firing on 0.2-5% of held-out tokens are
chosen at random. Held-out paragraphs are split in two halves: explanation and scoring.

For each feature:
  label      Claude (the `claude` CLI, model sonnet, no tools) sees the 5 most strongly activating 16-token windows from
             the explanation half, each token shown with its activation (0-10 scale), and writes a short label.
  simulate   In a separate call, given only the label, Claude predicts an activation (0-10) for every token of 10 windows
             from the scoring half: the 5 most activating and 5 chosen at random, shuffled. Score = correlation between
             predicted and true activations over all 160 tokens.
  control    The same simulation with the label of another, randomly chosen feature.
Automatic interpretability in this form: Bills et al., "Language models can explain neurons in language models"
(OpenAI, 2023).

    python label.py [threads]      # ~15 min (CPU + 120 Claude calls) → labels.json
"""
import json
import os
import random
import re
import subprocess
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from sae import LAYER, MAXLEN, NAME, SAE

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
WIN, N_FEATURES = 16, 40


def ask(prompt, schema):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", prompt, "--model", "sonnet", "--output-format", "json", "--json-schema", json.dumps(schema),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", ""]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
            return out, r.get("total_cost_usd") or 0.0
        time.sleep(5)
    raise RuntimeError(p.stderr[-300:])


def show(tokens, acts):
    return " ".join(f"{t!r}({a})" if a > 0 else repr(t) for t, a in zip(tokens, acts))


def corr(a, b):
    a, b = torch.tensor(a, dtype=torch.float), torch.tensor(b, dtype=torch.float)
    a, b = a - a.mean(), b - b.mean()
    d = a.norm() * b.norm()
    return (a @ b / d).item() if d > 0 else 0.0


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    ck = torch.load("../i07_sparse_autoencoder/sae_l3.pt")
    sae = SAE(896, 4096)
    sae.load_state_dict(ck["state"])
    scale = ck["scale"]
    texts = json.load(open("corpus.json"))
    random.Random(0).shuffle(texts)
    held = texts[:len(texts) // 10]                         # episode 7's held-out paragraphs
    halves = {"explain": held[:len(held) // 2], "score": held[len(held) // 2:]}
    data = {}
    with torch.no_grad():
        for name, paras in halves.items():
            toks, acts = [], []
            for t in paras:
                ids = tok(t, return_tensors="pt", truncation=True, max_length=MAXLEN).input_ids
                h = model(ids, output_hidden_states=True).hidden_states[LAYER][0, 1:] * scale
                acts.append(sae.encode(h))
                toks.append([tok.decode([i]) for i in ids[0, 1:].tolist()])
            data[name] = (toks, acts)
    F = torch.cat(data["explain"][1] + data["score"][1])
    freq = (F > 0).float().mean(0)
    cands = [k for k in range(F.shape[1]) if 0.002 < freq[k] < 0.05]
    rng = random.Random(1)
    feats = rng.sample(cands, N_FEATURES)

    def windows(name, k, n_top, n_rand, seed):
        toks, acts = data[name]
        cands_ = []
        for p, (tt, aa) in enumerate(zip(toks, acts)):
            for s in range(0, max(1, len(tt) - WIN + 1), WIN // 2):
                seg = aa[s:s + WIN, k]
                cands_.append((seg.max().item(), p, s))
        cands_.sort(reverse=True)
        top, seen = [], set()
        for m, p, s in cands_:
            if m <= 0 or len(top) == n_top:
                break
            if (p, s // WIN) in seen:
                continue
            seen.add((p, s // WIN)); top.append((p, s))
        r = random.Random(seed)
        rand = r.sample([(p, s) for _, p, s in cands_], n_rand)
        return top, rand

    maxact = {k: F[:, k].max().item() for k in feats}
    def get(name, k, p, s):
        toks, acts = data[name]
        tt = toks[p][s:s + WIN]
        aa = [int(round(10 * min(1.0, a / maxact[k]))) for a in acts[p][s:s + WIN, k].tolist()]
        return tt, aa

    out = {"features": [], "cost_usd": 0.0}
    lab_schema = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"], "additionalProperties": False}
    sim_schema = {"type": "object", "properties": {"windows": {"type": "array", "items": {"type": "array", "items": {"type": "integer"}}}},
                  "required": ["windows"], "additionalProperties": False}
    labels = {}
    t0 = time.time()
    for k in feats:
        top, _ = windows("explain", k, 5, 0, k)
        shown = "\n".join(show(*get("explain", k, p, s)) for p, s in top)
        prompt = ("Below are text windows from a language model's input. Each token is in quotes; tokens where a hidden "
                  "feature fires are followed by its activation (1-10) in parentheses. Write a short label (under 12 "
                  "words) saying what the feature responds to.\n\n" + shown)
        r, c = ask(prompt, lab_schema)
        labels[k] = r["label"]
        out["cost_usd"] += c
        print(f"feature {k} (freq {freq[k]:.4f}): {labels[k]}", flush=True)
    for k in feats:
        top, rand = windows("score", k, 5, 5, k)
        wins = top + rand
        random.Random(k).shuffle(wins)
        truth = [get("score", k, p, s) for p, s in wins]
        other = rng.choice([j for j in feats if j != k])
        res = {"feature": k, "frequency": freq[k].item(), "label": labels[k], "control_label": labels[other], "examples": []}
        for kind, lab in (("label", labels[k]), ("control", labels[other])):
            listing = "\n".join(f"window {i + 1}: " + json.dumps(tt) for i, (tt, _) in enumerate(truth))
            prompt = (f"A hidden feature of a language model is described as: \"{lab}\". For each window below (a JSON "
                      "list of tokens), predict the feature's activation on every token, as an integer from 0 (not "
                      "active, most tokens) to 10 (strongest). Return one list of integers per window, of the same "
                      "length as the window.\n\n" + listing)
            r, c = ask(prompt, sim_schema)
            out["cost_usd"] += c
            pred, true = [], []
            for (tt, aa), pw in zip(truth, r["windows"]):
                pw = (pw + [0] * len(aa))[:len(aa)]
                pred += pw; true += aa
            res[f"{kind}_correlation"] = corr(pred, true)
        res["examples"] = [{"tokens": tt, "acts": aa} for tt, aa in truth if max(aa) > 0][:2]
        out["features"].append(res)
        print(f"feature {k}: label r={res['label_correlation']:.2f} control r={res['control_correlation']:.2f} ({time.time() - t0:.0f}s, ${out['cost_usd']:.2f})", flush=True)
        json.dump(out, open("labels.json", "w"), indent=1)
    lc = [f["label_correlation"] for f in out["features"]]
    cc = [f["control_correlation"] for f in out["features"]]
    out["summary"] = {"mean_label_correlation": sum(lc) / len(lc), "mean_control_correlation": sum(cc) / len(cc),
                      "labels_above_0.5": sum(x > 0.5 for x in lc), "labels_below_0.2": sum(x < 0.2 for x in lc)}
    print(json.dumps(out["summary"]), flush=True)
    json.dump(out, open("labels.json", "w"), indent=1)


if __name__ == "__main__":
    main()
