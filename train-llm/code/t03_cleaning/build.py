"""Cleaning and deduplication, part 2: build three byte-level training sets from the same pool of stories.

    python build.py [DATA_DIR]   # writes data/{raw,clean,dirty,valid}.bin and build.json (a few minutes)

Pool: the first 300,000 training stories. raw = the pool as it is; clean = the pool minus the stories scan.py
removed (flags, duplicates); dirty = the pool with 30% of its stories replaced by copies of 1,000 stories drawn from
the pool (each copied about 90 times), a deliberately badly deduplicated dataset; dirty_heavy = 30% of the stories
replaced by copies of only 100 stories (each copied about 900 times). Stories are joined with a blank line
and stored as bytes (vocabulary 256), so no tokenizer is needed yet (episode 4).
"""
import json
import sys
from pathlib import Path

import numpy as np

D = Path(sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories")
SEP = "<|endoftext|>"
POOL = 300_000


def stories(path, limit=None):
    buf, n = [], 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip() == SEP:
                s = "".join(buf).strip()
                if s:
                    yield s
                    n += 1
                    if limit and n >= limit:
                        return
                buf = []
            else:
                buf.append(line)


def write(name, texts):
    b = "\n\n".join(texts).encode("utf-8")
    np.frombuffer(b, dtype=np.uint8).tofile(f"data/{name}.bin")
    return len(b)


Path("data").mkdir(exist_ok=True)
pool = list(stories(D / "TinyStoriesV2-GPT4-train.txt", POOL))
keep = set(np.load("keep_ids.npy").tolist())
clean = [s for i, s in enumerate(pool) if i in keep]
rng = np.random.default_rng(0)
favourites = rng.choice(len(pool), 1000, replace=False)
slots = rng.choice(len(pool), int(0.3 * len(pool)), replace=False)
dirty = list(pool)
for k, slot in enumerate(slots):
    dirty[slot] = pool[favourites[k % 1000]]
heavy = list(pool)
for k, slot in enumerate(slots):
    heavy[slot] = pool[favourites[k % 100]]
info = {"pool": len(pool), "clean": len(clean), "dirty_replaced": len(slots), "favourites": favourites.tolist(),
        "bytes": {"raw": write("raw", pool), "clean": write("clean", clean), "dirty": write("dirty", dirty), "dirty_heavy": write("dirty_heavy", heavy),
                  "valid": write("valid", list(stories(D / "TinyStoriesV2-GPT4-valid.txt")))}}
json.dump(info, open("build.json", "w"), indent=1)
print({k: v for k, v in info.items() if k != "favourites"})
