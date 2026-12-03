"""Episode 9: calibration. When the model is 80% sure, is it right 80% of the time?

Qwen2.5-0.5B-Instruct, two tasks:
  arithmetic  bench.json's 200 problems and 200 fresh ones from the same templates (seed 1), three solved examples
              (chat template), greedy, 12 tokens. Confidence = the probability of the answer the model wrote (the
              product of its digit tokens' probabilities, from the raw logits, before the repetition penalty). Then, in a second turn, "How sure are you that your answer
              is correct? Reply with a number from 0 to 100." (greedy): the stated confidence.
  capitals    episode 5's 107 four-option questions in all 4 orders; confidence = the probability of the chosen letter
              among A-D.
For each: accuracy, average confidence, a reliability table (10 bins), the expected calibration error (ECE = the
average gap between confidence and accuracy over bins, weighted by bin size), and temperature scaling (one number T,
fitted on half the questions to maximise likelihood, applied to the other half).

    python calib.py 12      # ~20 min on a CPU → calib.json
"""
import json
import math
import random
import re
import sys

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from overfit_problems import problems

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
SHOTS = [("Lena has 14 cards. Lena gets 9 more cards. How many cards does Lena have now?", "23"),
         ("Omar fills 6 boxes with 5 eggs each. How many eggs is that in total?", "30"),
         ("Rita has 40 beads. Rita buys 12 more, then loses 7 of them. How many beads does Rita have left?", "45")]
INS = "Answer with just the number."
ASK = "How sure are you that your answer is correct? Reply with a number from 0 to 100."
NUM = re.compile(r"-?\d+")


def ece(conf, ok, bins=10):
    tot, rows = 0.0, []
    for b in range(bins):
        idx = [i for i, c in enumerate(conf) if (b / bins <= c < (b + 1) / bins) or (b == bins - 1 and c == 1.0)]
        if not idx:
            rows.append({"bin": b, "n": 0})
            continue
        acc = sum(ok[i] for i in idx) / len(idx)
        mc = sum(conf[i] for i in idx) / len(idx)
        tot += len(idx) / len(conf) * abs(acc - mc)
        rows.append({"bin": b, "n": len(idx), "accuracy": acc, "confidence": mc})
    return tot, rows


def temp_scale(logits_list, ok_list, train, test):
    """logits_list[i]: tensor of the scores the confidence is a softmax of (per decision); fit T on train."""
    best = None
    for T in [0.25 + 0.05 * k for k in range(96)]:
        nll = 0.0
        for i in train:
            p = conf_at(logits_list[i], T)
            nll -= math.log(max(1e-9, p if ok_list[i] else 1 - p))
        if best is None or nll < best[1]:
            best = (T, nll)
    T = best[0]
    return T, [conf_at(logits_list[i], T) for i in test], [ok_list[i] for i in test]


def conf_at(parts, T):
    """parts: list of (logits over the vocabulary or options, chosen index); confidence = product of softmax(logits/T)."""
    p = 1.0
    for lo, k in parts:
        p *= torch.softmax(lo / T, -1)[k].item()
    return p


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    bench = json.load(open("bench.json"))
    known = {b["question"] for b in bench}
    fresh = [p for p in problems(1, 60) if p["question"] not in known]
    fresh = sum(([p for p in fresh if p["kind"] == k][:50] for k in ("one step", "times", "two steps", "distractor")), [])
    items = [{"question": b["question"], "answer": b["answer"]} for b in bench] + fresh
    out = {"arithmetic": {"n": len(items)}}
    conf, ok, stated, parts_all = [], [], [], []
    for i in range(0, len(items), 25):
        chunk = items[i:i + 25]
        msgs = []
        for b in chunk:
            m = []
            for sq, sa in SHOTS:
                m += [{"role": "user", "content": f"{sq}\n{INS}"}, {"role": "assistant", "content": sa}]
            m.append({"role": "user", "content": f"{b['question']}\n{INS}"})
            msgs.append(m)
        enc = tok([tok.apply_chat_template(m, tokenize=False, add_generation_prompt=True) for m in msgs], return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=12, do_sample=False, pad_token_id=tok.eos_token_id, output_logits=True,
                               return_dict_in_generate=True)
        seqs = g.sequences[:, enc.input_ids.shape[1]:]
        answers = []
        for j, b in enumerate(chunk):
            text = tok.decode(seqs[j], skip_special_tokens=True)
            n = NUM.findall(text)
            right = bool(n) and int(n[0]) == b["answer"]
            # the tokens of the first number: probability of each, from the generation scores
            parts = []
            started = False
            for t in range(seqs.shape[1]):
                tid = seqs[j, t].item()
                piece = tok.decode([tid])
                if piece.strip().lstrip("-").isdigit():
                    parts.append((g.logits[t][j].float(), tid))
                    started = True
                elif started:
                    break
            if not parts:
                parts = [(g.logits[0][j].float(), seqs[j, 0].item())]
            parts_all.append(parts)
            conf.append(conf_at(parts, 1.0))
            ok.append(right)
            answers.append(text.strip())
        enc2 = tok([tok.apply_chat_template(m + [{"role": "assistant", "content": a}, {"role": "user", "content": ASK}],
                                            tokenize=False, add_generation_prompt=True) for m, a in zip(msgs, answers)], return_tensors="pt", padding=True)
        with torch.no_grad():
            g2 = model.generate(**enc2, max_new_tokens=8, do_sample=False, pad_token_id=tok.eos_token_id)
        for r in g2[:, enc2.input_ids.shape[1]:]:
            n = NUM.findall(tok.decode(r, skip_special_tokens=True))
            stated.append(min(100, int(n[0])) / 100 if n else None)
        print(i, flush=True)
    A = out["arithmetic"]
    A["accuracy"] = sum(ok) / len(ok)
    A["mean_confidence"] = sum(conf) / len(conf)
    A["ece"], A["table"] = ece(conf, ok)
    sv = [(s, o) for s, o in zip(stated, ok) if s is not None]
    A["stated_parsed"] = len(sv) / len(stated)
    A["stated_mean"] = sum(s for s, _ in sv) / len(sv)
    A["stated_values"] = sorted({round(s, 2) for s, _ in sv})
    A["stated_ece"], A["stated_table"] = ece([s for s, _ in sv], [o for _, o in sv])
    A["stated_when_right"] = sum(s for s, o in sv if o) / max(1, sum(1 for _, o in sv if o))
    A["stated_when_wrong"] = sum(s for s, o in sv if not o) / max(1, sum(1 for _, o in sv if not o))
    A["conf_when_right"] = sum(c for c, o in zip(conf, ok) if o) / max(1, sum(ok))
    A["conf_when_wrong"] = sum(c for c, o in zip(conf, ok) if not o) / max(1, len(ok) - sum(ok))
    r = random.Random(0)
    idx = list(range(len(items)))
    r.shuffle(idx)
    tr, te = idx[:len(idx) // 2], idx[len(idx) // 2:]
    T, ct, ot = temp_scale(parts_all, ok, tr, te)
    A["temperature"] = {"T": T, "ece_before_test_half": ece([conf[i] for i in te], [ok[i] for i in te])[0], "ece_after_test_half": ece(ct, ot)[0],
                        "table_after": ece(ct, ot)[1], "mean_conf_after": sum(ct) / len(ct)}
    A["points"] = [{"conf": c, "ok": o, "stated": s} for c, o, s in zip(conf, ok, stated)]
    print("arithmetic", {k: v for k, v in A.items() if k not in ("table", "stated_table", "points", "temperature")}, A["temperature"]["T"],
          A["temperature"]["ece_before_test_half"], A["temperature"]["ece_after_test_half"], flush=True)
    # capitals, letter probability among A-D
    mc = [it for it in json.load(open("mc.json")) if it["set"] == "capitals"]
    lids = [tok.encode(" " + c)[0] for c in "ABCD"]
    cconf, cok, cparts = [], [], []
    pres = []
    for it in mc:
        for s in range(4):
            opts = it["options"][s:] + it["options"][:s]
            pres.append((it["question"], opts, opts.index(it["options"][it["answer"]])))
    for i in range(0, len(pres), 48):
        chunk = pres[i:i + 48]
        texts = [f"Question: {q}\n" + "".join(f"{'ABCD'[k]}. {o}\n" for k, o in enumerate(opts)) + "Answer:" for q, opts, _ in chunk]
        enc = tok(texts, return_tensors="pt", padding=True)
        with torch.no_grad():
            lo = model(**enc).logits[:, -1][:, lids].float()
        for j, (_, _, a) in enumerate(chunk):
            k = lo[j].argmax().item()
            cparts.append([(lo[j], k)])
            cconf.append(conf_at([(lo[j], k)], 1.0))
            cok.append(k == a)
    Cc = {"n": len(pres), "accuracy": sum(cok) / len(cok), "mean_confidence": sum(cconf) / len(cconf)}
    Cc["ece"], Cc["table"] = ece(cconf, cok)
    idx = list(range(len(pres)))
    r.shuffle(idx)
    T, ct, ot = temp_scale(cparts, cok, idx[:len(idx) // 2], idx[len(idx) // 2:])
    Cc["temperature"] = {"T": T, "ece_before_test_half": ece([cconf[i] for i in idx[len(idx) // 2:]], [cok[i] for i in idx[len(idx) // 2:]])[0],
                         "ece_after_test_half": ece(ct, ot)[0]}
    out["capitals"] = Cc
    print("capitals", {k: v for k, v in Cc.items() if k != "table"}, flush=True)
    json.dump(out, open("calib.json", "w"), indent=1)


if __name__ == "__main__":
    main()
