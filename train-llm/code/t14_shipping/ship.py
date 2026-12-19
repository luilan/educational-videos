"""Shipping it: smaller files, faster generation, same quality?

    python ship.py MODEL.pt [OUT.json]       # ~15 minutes

For the final model: file size in float32, float16 and int8 (PyTorch dynamic quantisation of every linear layer); test
loss per character for float32 and int8 (200 test stories, as in episode 10); generation speed, tokens per second for
200 tokens, without and with the KV cache, on 4 threads (a laptop-like setting), float32 and int8, median of 3 runs;
and the int8 model's instruction following on the 300 test requests of episode 12 (compare eval_dpo.json).
"""
import io
import json
import math
import random
import sys
import time
from pathlib import Path

import torch
from tokenizers import Tokenizer

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from fastgen import generate_cached  # noqa: E402
from finetune import load  # noqa: E402

torch.set_num_threads(4)
MODEL = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "ship.json"
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json")); eot = tk.token_to_id("<|endoftext|>")
m, cfg = load(MODEL); m.eval()
q = torch.ao.quantization.quantize_dynamic(load(MODEL)[0].eval(), {torch.nn.Linear}, dtype=torch.qint8)


def size(sd):
    b = io.BytesIO(); torch.save(sd, b); return len(b.getvalue())


res = {"model": MODEL, "params": m.n_params(False)}
res["bytes"] = {"float32": size(m.state_dict()), "float16": size({k: v.half() for k, v in m.state_dict().items()}),
                "int8": size(q.state_dict())}


def stories(path):
    buf = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == "<|endoftext|>":
                s = "".join(buf).strip(); buf = []
                if s:
                    yield s
            else:
                buf.append(line)


rng = random.Random(0)
test = [s for s in rng.sample(list(stories("/data/videos/datasets/tinystories/TinyStoriesV2-GPT4-valid.txt")), 400)
        if len(tk.encode(s).ids) < cfg["ctx"] - 1][:200]


def loss_per_char(model):
    tot = chars = 0
    with torch.no_grad():
        for s in test:
            ids = [eot] + tk.encode(s).ids
            x = torch.tensor([ids])
            logits, _ = model(x[:, :-1])
            tot += float(torch.nn.functional.cross_entropy(logits[0], x[0, 1:], reduction="sum"))
            chars += len(tk.decode(ids[1:]))
    return tot / chars


res["loss_per_char"] = {"float32": loss_per_char(m), "int8": loss_per_char(q)}
prompt = [eot] + tk.encode("Once upon a time").ids
speed = {}
for name, model in (("float32", m), ("int8", q)):
    plain, cached = [], []
    for rep in range(3):                                  # median of 3 runs
        torch.manual_seed(rep); t0 = time.perf_counter()
        with torch.no_grad():
            model.generate(torch.tensor([prompt]), 200, temperature=0.8, top_k=50)
        plain.append(200 / (time.perf_counter() - t0))
        torch.manual_seed(rep); t0 = time.perf_counter()
        ids = generate_cached(model, prompt, 200)
        cached.append(len(ids) / (time.perf_counter() - t0))
    speed[name] = {"no_cache_tok_s": sorted(plain)[1], "cache_tok_s": sorted(cached)[1]}
res["speed_4_threads"] = speed
res["sample_int8"] = tk.decode(generate_cached(q, prompt, 120))

# instruction following of the int8 model on the 300 test requests of episode 12 (same seeds as evaluate.py)
import re  # noqa: E402
import numpy as np  # noqa: E402
from finetune import FMT  # noqa: E402
torch.set_num_threads(12)
rows = [json.loads(l) for l in open(HERE.parent / "t12_instruction_tuning/data/test.jsonl")]
used = []
for i, r in enumerate(rows):
    torch.manual_seed(i)
    story = tk.decode(generate_cached(q, [eot] + tk.encode(FMT.format(prompt=r["prompt"])).ids, 200, temperature=0.8, top_k=50, eot=eot))
    used.append([bool(re.search(rf"\b{re.escape(w)}\b", story, re.I)) for w in r["words"]])
res["int8_follow"] = {"word_share": float(np.mean(used)), "all_three": float(np.mean([all(u) for u in used]))}
print("int8 instruction following:", res["int8_follow"])
for k, v in res["bytes"].items():
    print(f"{k:8s} file: {v / 1e6:.1f} MB")
print("loss per char:", {k: round(v, 4) for k, v in res["loss_per_char"].items()})
print("tokens/s (4 threads):", {k: {kk: round(vv) for kk, vv in v.items()} for k, v in speed.items()})
json.dump(res, open(OUT, "w"), indent=1)
