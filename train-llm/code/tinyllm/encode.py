"""Encode the full TinyStories training and test files with the series tokenizer (4,096 pieces, episode 4).

    python encode.py [DATA_DIR] [OUT_DIR]    # ~20 minutes; writes train.bin, valid.bin (uint16), meta.json

Stories are cleaned as in episode 3 (the 15,937 flagged stories are dropped, using t03's keep_ids.npy) and separated
by the <|endoftext|> token.
"""
import json
import sys
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer

D = Path(sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else D / "tok4096")
HERE = Path(__file__).parent
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
EOT = tk.token_to_id("<|endoftext|>")
keep = np.zeros(3_000_000, dtype=bool)
keep[np.load(HERE.parent / "t03_cleaning" / "keep_ids.npy")] = True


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


OUT.mkdir(parents=True, exist_ok=True)
meta = {}
for split, fname, filt in (("valid", "TinyStoriesV2-GPT4-valid.txt", False), ("train", "TinyStoriesV2-GPT4-train.txt", True)):
    n_kept, n_tok, batch = 0, 0, []
    with open(OUT / f"{split}.bin", "wb") as out:
        def flush(batch):
            global_ids = []
            for enc in tk.encode_batch(batch):
                global_ids += enc.ids + [EOT]
            arr = np.array(global_ids, dtype=np.uint16)
            arr.tofile(out)
            return len(arr)
        for i, s in enumerate(stories(D / fname)):
            if filt and not keep[i]:
                continue
            batch.append(s); n_kept += 1
            if len(batch) == 10000:
                n_tok += flush(batch); batch = []
                if n_kept % 200000 == 0:
                    print(split, n_kept, n_tok, flush=True)
        if batch:
            n_tok += flush(batch)
    meta[split] = {"stories": n_kept, "tokens": n_tok}
    print(split, meta[split], flush=True)
json.dump(meta, open(OUT / "meta.json", "w"), indent=1)
