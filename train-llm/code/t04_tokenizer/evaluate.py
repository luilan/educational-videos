"""Training a tokenizer, part 2: loss per character, the only fair way to compare tokenizers.

    python evaluate.py       # needs model_<V>.pt; adds the byte model of episode 3; writes eval.json (~10 minutes)

A model's loss per token can't be compared across tokenizers: bigger tokens carry more text, so they are harder to
predict. Instead we measure loss per character: for 2,000 random windows of 256 tokens of the test set, the total loss
of the predicted tokens divided by the number of characters those tokens decode to. For the byte model of episode 3
(raw data, seed 0) tokens are bytes. Also: seconds per training step for each run, from its log.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer

sys.path.insert(0, str(Path(__file__).parent.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(8)


def score(model_path, valid_path, dtype, decode):
    ck = torch.load(model_path)
    m = GPT(Config(**ck["config"])); m.load_state_dict(ck["state"]); m.eval()
    va = np.memmap(valid_path, dtype=dtype, mode="r")
    st = np.random.default_rng(7).integers(0, len(va) - 257, 2000)
    tot_loss, tot_chars, tot_tokens = 0.0, 0, 0
    with torch.no_grad():
        for i in range(0, 2000, 100):
            x = torch.from_numpy(np.stack([va[s:s + 257].astype(np.int64) for s in st[i:i + 100]]))
            logits, _ = m(x[:, :-1])
            l = torch.nn.functional.cross_entropy(logits.reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1), reduction="sum")
            tot_loss += float(l)
            tot_tokens += x[:, 1:].numel()
            tot_chars += sum(len(decode(row[1:].tolist())) for row in x)
    return {"loss_per_token": tot_loss / tot_tokens, "loss_per_char": tot_loss / tot_chars,
            "bits_per_char": tot_loss / tot_chars / np.log(2), "chars_per_token": tot_chars / tot_tokens}


res = {}
byte_dir = Path(__file__).parent.parent / "t03_cleaning"
res["256 (bytes)"] = score(byte_dir / "model_raw.pt", byte_dir / "data/valid.bin", np.uint8,
                           lambda ids: bytes(ids).decode("utf-8", errors="replace"))
res["256 (bytes)"]["step_s"] = json.load(open(byte_dir / "run_raw.json"))["seconds"] / 7000
for V in (1024, 4096, 8192, 16384):
    tk = Tokenizer.from_file(f"tok_{V}.json")
    r = score(f"model_{V}.pt", f"data/{V}_valid.bin", np.uint16, lambda ids: tk.decode(ids, skip_special_tokens=False))
    log = json.load(open(f"run_{V}.json"))
    r["step_s"] = log["seconds"] / 7000
    r["params"] = log["params"]
    res[str(V)] = r
for k, r in res.items():
    print(f"{k:12s}: loss/token {r['loss_per_token']:.3f}, {r['chars_per_token']:.2f} chars/token, "
          f"loss/char {r['loss_per_char']:.4f} ({r['bits_per_char']:.3f} bits), {r['step_s'] * 1000:.0f} ms/step")
json.dump(res, open("eval.json", "w"), indent=1)
