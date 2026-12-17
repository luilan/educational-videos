"""Cleaning and deduplication, part 3: does a model trained on duplicated data recite it?

    python memo.py           # needs the models of train_all.sh and train_extra.sh; writes memo.json (~30 minutes)

For 200 of the 1,000 "favourite" stories (copied ~90 times into the dirty set), the 100 favourites of the heavy set
(copied ~900 times; these are the first 100 of the 1,000) and 200 ordinary pool stories, give each
model the first 100 characters and let it continue greedily for 150 characters. Recall = how many of the next 150
characters match the real story before the first difference (exact prefix), averaged; a story counts as "recited" if
all 150 match. We also measure each model's test loss more precisely than the training log does: 2,000 random
windows of 256 bytes from the test set (the same windows for every model), with a 95% interval from the spread of
per-window losses.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).parent.parent / "tinyllm"))
from model import GPT, Config  # noqa: E402

torch.set_num_threads(8)
info = json.load(open("build.json"))
raw = np.fromfile("data/raw.bin", dtype=np.uint8).tobytes().decode("utf-8").split("\n\n")
fav = info["favourites"][:200]
fav100 = info["favourites"][:100]
rng = np.random.default_rng(1)
others = [int(i) for i in rng.choice(len(raw), 600, replace=False) if int(i) not in set(info["favourites"])][:200]


def load(name):
    ck = torch.load(f"model_{name}.pt")
    m = GPT(Config(**ck["config"])); m.load_state_dict(ck["state"]); m.eval()
    return m


def recall(m, ids, P=100, N=150):
    pref = []
    for i in ids:
        s = raw[i].encode("utf-8")
        if len(s) < P + N:
            continue
        x = torch.tensor([list(s[:P])])
        with torch.no_grad():
            for _ in range(N):
                logits, _ = m(x[:, -256:])
                x = torch.cat([x, logits[:, -1].argmax(-1, keepdim=True)], 1)
        out, truth = bytes(x[0, P:].tolist()), s[P:P + N]
        k = next((j for j in range(N) if out[j] != truth[j]), N)
        pref.append(k)
    pref = np.array(pref)
    return {"n": int(len(pref)), "mean_prefix": float(pref.mean()), "recited": float((pref == N).mean())}


va = np.memmap("data/valid.bin", dtype=np.uint8, mode="r")
starts = np.random.default_rng(7).integers(0, len(va) - 257, 2000)
XV = torch.from_numpy(np.stack([va[s_:s_ + 257].astype(np.int64) for s_ in starts]))


def test_loss(m):
    ls = []
    with torch.no_grad():
        for i in range(0, len(XV), 100):
            x = XV[i:i + 100]
            logits, _ = m(x[:, :-1])
            l = torch.nn.functional.cross_entropy(logits.reshape(-1, 256), x[:, 1:].reshape(-1), reduction="none")
            ls += l.view(len(x), -1).mean(1).tolist()
    ls = np.array(ls)
    return {"mean": float(ls.mean()), "ci95": float(1.96 * ls.std() / np.sqrt(len(ls))), "per_window": ls.tolist()}


MODELS = {"raw": "raw", "clean": "clean", "dirty": "dirty", "raw_s1": "raw_s1", "clean_s1": "clean_s1",
          "dirty_s1": "dirty_s1", "dirty_heavy": "dirty_heavy_s0"}
res, per = {}, {}
for key, f in MODELS.items():
    m = load(f)
    tl = test_loss(m)
    per[key] = np.array(tl["per_window"])
    res[key] = {"test_loss": {k: v for k, v in tl.items() if k != "per_window"}, "favourites_x90": recall(m, fav),
                "favourites_x900": recall(m, fav100), "others": recall(m, others)}
    print(key, res[key], flush=True)
for a, b in (("clean", "raw"), ("dirty", "raw"), ("clean_s1", "raw_s1"), ("dirty_s1", "raw_s1"), ("raw_s1", "raw"),
             ("dirty_heavy", "raw")):
    d = per[a] - per[b]
    res[f"{a}_minus_{b}"] = {"mean": float(d.mean()), "ci95": float(1.96 * d.std() / np.sqrt(len(d)))}
    print(f"{a} - {b} (same windows): {d.mean():+.4f} +- {1.96 * d.std() / np.sqrt(len(d)):.4f}")
json.dump(res, open("memo.json", "w"), indent=1)
