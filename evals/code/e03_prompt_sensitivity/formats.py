"""Episode 3: the prompt changes the score (format sensitivity; Sclar et al., "Quantifying Language Models'
Sensitivity to Spurious Features in Prompt Design", 2023).

Two models of the same size, Qwen2.5-0.5B-Instruct and the base model Qwen2.5-0.5B, answer the 200 problems of
bench.json in 12 prompt formats, every one of them reasonable:
  labels    "Q: … A:", "Question: … Answer:", "Problem: … Solution:"
  examples  none, or three solved problems (not in the benchmark) in the same format
  wrapper   the chat template (examples as earlier turns), or plain text
Every format asks for the number (the answer cue is the label), greedy decoding, at most 12 new tokens; the score is
the first number in the output.

    python formats.py 12      # threads; ~30 min on a CPU → formats.json
"""
import json
import re
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODELS = {"instruct": "Qwen/Qwen2.5-0.5B-Instruct", "base": "Qwen/Qwen2.5-0.5B"}
LABELS = [("Q:", "A:"), ("Question:", "Answer:"), ("Problem:", "Solution:")]
SHOTS = [("Lena has 14 cards. Lena gets 9 more cards. How many cards does Lena have now?", "23"),
         ("Omar fills 6 boxes with 5 eggs each. How many eggs is that in total?", "30"),
         ("Rita has 40 beads. Rita buys 12 more, then loses 7 of them. How many beads does Rita have left?", "45")]
NUM = re.compile(r"-?\d[\d,]*")


def build(tok, q, labels, shots, wrapper):
    ql, al = labels
    ex = SHOTS if shots else []
    if wrapper == "plain":
        text = "".join(f"{ql} {sq}\n{al} {sa}\n\n" for sq, sa in ex) + f"{ql} {q}\n{al}"
        return text
    msgs = []
    for sq, sa in ex:
        msgs += [{"role": "user", "content": f"{ql} {sq}\n{al}"}, {"role": "assistant", "content": sa}]
    msgs.append({"role": "user", "content": f"{ql} {q}\n{al}"})
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)


def first_num(s):
    m = [x for x in NUM.findall(s) if x.replace(",", "").lstrip("-")]
    return int(m[0].replace(",", "")) if m else None


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    bench = json.load(open("bench.json"))
    out = {"formats": [], "scores": {}, "outputs": {}}
    fmts = [(lab, shots, wrap) for wrap in ("chat", "plain") for shots in (0, 3) for lab in LABELS]
    out["formats"] = [f"{w} · {s} examples · {l[0]}/{l[1]}" for l, s, w in fmts]
    t0 = time.time()
    for mname, path in MODELS.items():
        tok = AutoTokenizer.from_pretrained(path)
        tok.padding_side = "left"
        model = AutoModelForCausalLM.from_pretrained(path, dtype=torch.float32).eval()
        out["scores"][mname], out["outputs"][mname] = {}, {}
        for (lab, shots, wrap), fname in zip(fmts, out["formats"]):
            res = []
            for i in range(0, len(bench), 50):
                chunk = bench[i:i + 50]
                enc = tok([build(tok, b["question"], lab, shots, wrap) for b in chunk], return_tensors="pt", padding=True)
                with torch.no_grad():
                    g = model.generate(**enc, max_new_tokens=12, do_sample=False, pad_token_id=tok.eos_token_id)
                res += [tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
            acc = sum(first_num(o) == b["answer"] for o, b in zip(res, bench)) / len(bench)
            out["scores"][mname][fname] = acc
            out["outputs"][mname][fname] = res
            print(mname, fname, round(acc, 3), f"{time.time() - t0:.0f}s", repr(res[0][:40]), flush=True)
            json.dump(out, open("formats.json", "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
