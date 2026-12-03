"""Episode 5: multiple choice, scored two ways (the choices made by evaluation harnesses such as lm-evaluation-harness).

Qwen2.5-0.5B-Instruct and the base model Qwen2.5-0.5B on mc.json (capitals and arithmetic, 4 options each), every
question in all 4 cyclic
orders of its options. Prompt (plain text, as harnesses use):
    Question: What is the capital of France?
    A. Tehran
    B. Lima
    C. Dhaka
    D. Paris
    Answer:
Methods:
  generated letter   greedy, 4 new tokens, the first letter A-D written (none = wrong)
  letter probability the most probable of the next tokens " A", " B", " C", " D"
  option probability without the list of options ("Question: … Answer:"), the summed log-probability of each option's
                     text as the continuation; the highest wins (does not depend on the order)
  per token          the same, divided by the number of tokens of the option (length normalisation)
Also: which letter each letter method picks (position bias), and questions right in all 4 orders.

    python make_mc.py   # → mc.json
    python mc.py 8      # ~15 min on a CPU → mc_results.json
"""
import json
import re
import sys

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

MODELS = {"instruct": "Qwen/Qwen2.5-0.5B-Instruct", "base": "Qwen/Qwen2.5-0.5B"}
L = "ABCD"


def listed(q, opts):
    return f"Question: {q}\n" + "".join(f"{L[i]}. {o}\n" for i, o in enumerate(opts)) + "Answer:"


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    items = json.load(open("mc.json"))
    pres = []
    for it in items:
        for s in range(4):
            opts = it["options"][s:] + it["options"][:s]
            pres.append({"id": it["id"], "shift": s, "options": opts, "answer": opts.index(it["options"][it["answer"]]),
                         "question": it["question"]})
    out = {"items": len(items), "presentations": len(pres), "models": {}}
    for mname, path in MODELS.items():
        tok = AutoTokenizer.from_pretrained(path)
        tok.padding_side = "left"
        model = AutoModelForCausalLM.from_pretrained(path, dtype=torch.float32).eval()
        letter_ids = [tok.encode(" " + c)[0] for c in L]
        gen, lp = [], []
        for i in range(0, len(pres), 48):
            chunk = pres[i:i + 48]
            enc = tok([listed(p["question"], p["options"]) for p in chunk], return_tensors="pt", padding=True)
            with torch.no_grad():
                logits = model(**enc).logits[:, -1]
                g = model.generate(**enc, max_new_tokens=4, do_sample=False, pad_token_id=tok.eos_token_id)
            lp += logits[:, letter_ids].argmax(-1).tolist()
            for r in g[:, enc.input_ids.shape[1]:]:
                m = re.search(r"[ABCD]", tok.decode(r, skip_special_tokens=True))
                gen.append(L.index(m.group(0)) if m else -1)
        # option probability (cloze), once per question
        cl_sum, cl_tok, lens = {}, {}, {}
        for it in items:
            ctx = f"Question: {it['question']}\nAnswer:"
            cids = tok(ctx).input_ids
            sums, per, ln = [], [], []
            for o in it["options"]:
                oids = tok(" " + o).input_ids
                ids = torch.tensor([cids + oids])
                with torch.no_grad():
                    lo = model(ids).logits[0, len(cids) - 1:-1].log_softmax(-1)
                s = lo[torch.arange(len(oids)), torch.tensor(oids)].sum().item()
                sums.append(s)
                per.append(s / len(oids))
                ln.append(len(oids))
            cl_sum[it["id"]], cl_tok[it["id"]], lens[it["id"]] = sums, per, ln
        res = {}
        for setname in ("capitals", "arithmetic"):
            ids = {it["id"] for it in items if it["set"] == setname}
            P = [(i, p) for i, p in enumerate(pres) if p["id"] in ids]
            r_ = {}
            for name, preds in (("generated letter", gen), ("letter probability", lp)):
                ok = [preds[i] == p["answer"] for i, p in P]
                pr = [preds[i] for i, _ in P]
                by_id = {}
                for o, (_, p) in zip(ok, P):
                    by_id.setdefault(p["id"], []).append(o)
                r_[name] = {"accuracy": sum(ok) / len(ok),
                            "picked_letter": [sum(x == k for x in pr) / len(pr) for k in range(4)],
                            "no_letter": sum(x == -1 for x in pr) / len(pr),
                            "accuracy_by_position": [sum(o for o, (_, p) in zip(ok, P) if p["answer"] == k) / sum(p["answer"] == k for _, p in P) for k in range(4)],
                            "right_in_all_4_orders": sum(all(v) for v in by_id.values()) / len(by_id),
                            "right_in_some_order": sum(any(v) for v in by_id.values()) / len(by_id)}
            sub = [it for it in items if it["set"] == setname]
            for name, sc in (("option probability", cl_sum), ("per token", cl_tok)):
                picks = {it["id"]: max(range(4), key=lambda k: sc[it["id"]][k]) for it in sub}
                ok = [picks[it["id"]] == it["answer"] for it in sub]
                shortest = [picks[it["id"]] == min(range(4), key=lambda k: lens[it["id"]][k]) for it in sub]
                r_[name] = {"accuracy": sum(ok) / len(ok), "picked_shortest_option": sum(shortest) / len(shortest),
                            "mean_tokens_picked": sum(lens[it["id"]][picks[it["id"]]] for it in sub) / len(sub),
                            "mean_tokens_right": sum(lens[it["id"]][it["answer"]] for it in sub) / len(sub)}
            r_["chance_shortest"] = sum(sum(1 for x in lens[it["id"]] if x == min(lens[it["id"]])) / 4 for it in sub) / len(sub)
            res[setname] = r_
        out["models"][mname] = res
        out.setdefault("predictions", {})[mname] = {"generated": gen, "letter": lp, "cloze_sum": cl_sum, "cloze_per_token": cl_tok, "lens": lens}
        for setname, r_ in res.items():
            print(mname, setname, {k: (round(v, 3) if isinstance(v, float) else {a: (round(b, 3) if isinstance(b, float) else [round(x, 3) for x in b]) for a, b in v.items()}) for k, v in r_.items()}, flush=True)
    out["presentation_list"] = pres
    json.dump(out, open("mc_results.json", "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
