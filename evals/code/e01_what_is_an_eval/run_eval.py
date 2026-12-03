"""Episode 1: one model, one benchmark, many reasonable scores.

Qwen2.5-0.5B-Instruct answers the 200 problems of bench.json (make_bench.py) under every combination of:
  prompt      direct   "<question>\\nAnswer with just the number."
              steps    "<question>\\nThink step by step, then give the final answer on the last line as 'Answer: <number>'."
              3-shot   three solved examples (other problems, not in the benchmark) as earlier turns, then direct
  decoding    greedy, or one sample at temperature 0.7 (seed 0)
  max tokens  256, or 24
and then scores every output four ways:
  strict      the whole output is exactly the number
  first       the first number in the output
  last        the last number in the output
  tagged      the number after "Answer:" (none if absent)
All outputs are saved, so other episodes can re-score them.

    python run_eval.py 8      # threads; ~40 min on a CPU → outputs.json, scores.json
"""
import json
import re
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
SHOTS = [("Lena has 14 cards. Lena gets 9 more cards. How many cards does Lena have now?", "23"),
         ("Omar fills 6 boxes with 5 eggs each. How many eggs is that in total?", "30"),
         ("Rita has 40 beads. Rita buys 12 more, then loses 7 of them. How many beads does Rita have left?", "45")]
PROMPTS = {
    "direct": lambda q: [{"role": "user", "content": f"{q}\nAnswer with just the number."}],
    "steps": lambda q: [{"role": "user", "content": f"{q}\nThink step by step, then give the final answer on the last "
                                                     "line as 'Answer: <number>'."}],
    "3-shot": lambda q: sum([[{"role": "user", "content": f"{sq}\nAnswer with just the number."},
                              {"role": "assistant", "content": sa}] for sq, sa in SHOTS], []) +
                        [{"role": "user", "content": f"{q}\nAnswer with just the number."}],
}
NUM = re.compile(r"-?\d[\d,]*")


def nums(s):
    return [int(x.replace(",", "")) for x in NUM.findall(s) if x.replace(",", "").lstrip("-")]


def follows_format(out, prompt):
    """Did the output use the format the prompt asked for? (direct/3-shot: only a number; steps: an 'Answer:' line)"""
    if prompt == "steps":
        return re.search(r"Answer:", out) is not None
    return re.fullmatch(r"\s*-?\d[\d,]*\.?\s*", out) is not None


def score(out, ans):
    n = nums(out)
    tag = re.search(r"Answer:\s*\**\s*(-?\d[\d,]*)", out)
    return {"strict": out.strip().rstrip(".") == str(ans),
            "first": bool(n) and n[0] == ans,
            "last": bool(n) and n[-1] == ans,
            "tagged": bool(tag) and int(tag.group(1).replace(",", "")) == ans}


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    bench = json.load(open("bench.json"))
    outputs, t0 = {}, time.time()
    for pname, pf in PROMPTS.items():
        for dec in ("greedy", "sample T=0.7"):
            for mt in (256, 24):
                key = f"{pname} | {dec} | {mt} tokens"
                torch.manual_seed(0)
                res = []
                for i in range(0, len(bench), 25):
                    chunk = bench[i:i + 25]
                    texts = [tok.apply_chat_template(pf(b["question"]), tokenize=False, add_generation_prompt=True) for b in chunk]
                    enc = tok(texts, return_tensors="pt", padding=True)
                    with torch.no_grad():
                        kw = dict(do_sample=False) if dec == "greedy" else dict(do_sample=True, temperature=0.7, top_p=1.0, top_k=0)
                        g = model.generate(**enc, max_new_tokens=mt, pad_token_id=tok.eos_token_id, **kw)
                    res += [tok.decode(r, skip_special_tokens=True) for r in g[:, enc.input_ids.shape[1]:]]
                outputs[key] = res
                print(key, f"{time.time() - t0:.0f}s", repr(res[0][:80]), flush=True)
                json.dump(outputs, open("outputs.json", "w"), indent=0, ensure_ascii=False)
    scores = {}
    for key, res in outputs.items():
        per = [score(o, b["answer"]) for o, b in zip(res, bench)]
        scores[key] = {m: sum(p[m] for p in per) / len(per) for m in ("strict", "first", "last", "tagged")}
        scores[key]["follows_format"] = sum(follows_format(o, key.split(" | ")[0]) for o in res) / len(res)
        scores[key]["boxed"] = sum("\\boxed" in o for o in res) / len(res)
        print(key, {m: round(v, 3) for m, v in scores[key].items()}, flush=True)
    json.dump(scores, open("scores.json", "w"), indent=1)


if __name__ == "__main__":
    main()
