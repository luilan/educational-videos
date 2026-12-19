"""Show the longest stretches of model samples found verbatim in the training data (the text behind learned.json).

    python copies.py MODEL.pt [OUT.json]     # needs index13.py's index; ~5 minutes

Regenerates the 200 "Once upon a time" samples of learned.py (same seeds; tiny numeric differences between thread
counts can change a few samples) and prints the three longest copied runs, and which training-set phrases they are.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(4)
MODEL = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "copies.json"
IDX = np.load("/data/videos/datasets/tinystories/tok4096/train13.npy", mmap_mode="r")
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
EOT = tk.token_to_id("<|endoftext|>")
ck = torch.load(MODEL, weights_only=False)
m = GPT(Config(**ck["config"])); m.load_state_dict(ck["state"] if "state" in ck else ck["model"]); m.eval()
K, P = 13, np.uint64(1000003)


def windows(ids):
    ids = np.array(ids, dtype=np.uint64)
    n = len(ids) - K + 1
    if n <= 0:
        return np.zeros(0, dtype=np.uint64)
    h = np.zeros(n, dtype=np.uint64)
    for k in range(K):
        h *= P
        h += ids[k:k + n]
    return h


def in_train(h):
    pos = np.minimum(np.searchsorted(IDX, h), len(IDX) - 1)
    return IDX[pos] == h


prompt = [EOT] + tk.encode("Once upon a time").ids
runs = []
for i in range(200):
    torch.manual_seed(1000 + i)
    with torch.no_grad():
        out = m.generate(torch.tensor([prompt]), 150, temperature=0.8, top_k=50)
    ids = out[0, len(prompt):].tolist()
    if EOT in ids:
        ids = ids[:ids.index(EOT)]
    f = in_train(windows(ids))
    j = 0
    while j < len(f):
        if f[j]:
            k = j
            while k < len(f) and f[k]:
                k += 1
            runs.append({"sample": i, "tokens": k - j + K - 1, "text": tk.decode(ids[j:k + K - 1])})
            j = k
        else:
            j += 1
runs.sort(key=lambda r: -r["tokens"])
for r in runs[:3]:
    print(r["tokens"], repr(r["text"]))
json.dump({"model": MODEL, "longest": runs[:10], "runs": len(runs)}, open(OUT, "w"), indent=1)
