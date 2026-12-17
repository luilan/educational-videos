"""Training a tokenizer: byte-level BPE on our stories, at four vocabulary sizes.

    python tok.py            # needs ../t03_cleaning/data/{clean,valid}.bin; writes tok_<V>.json, data/<V>_{train,valid}.bin, tok.json

For V in 1024, 4096, 8192, 16384 we train a byte-level BPE tokenizer (Hugging Face `tokenizers`) on the cleaned pool
of 300,000 stories from episode 3, then encode the pool and the test set. We measure characters per token, the
number of parameters the embedding table costs at width 128 (V x 128, tied with the output layer), how a sample
sentence is split, and how many tokens the longest stories need.
"""
import json
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

SRC = Path(__file__).parent.parent / "t03_cleaning" / "data"
train_text = np.fromfile(SRC / "clean.bin", dtype=np.uint8).tobytes().decode("utf-8")
valid_text = np.fromfile(SRC / "valid.bin", dtype=np.uint8).tobytes().decode("utf-8")
stories = train_text.split("\n\n")
SAMPLE = "Once upon a time, there was a little girl named Lily. She loved to play outside in the sunshine."
Path("data").mkdir(exist_ok=True)
res = {"train_chars": len(train_text), "valid_chars": len(valid_text), "sizes": {}}
for V in (1024, 4096, 8192, 16384):
    tk = Tokenizer(models.BPE())
    tk.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tk.decoder = decoders.ByteLevel()
    tr = trainers.BpeTrainer(vocab_size=V, special_tokens=["<|endoftext|>"], initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    tk.train_from_iterator(stories, trainer=tr)
    tk.save(f"tok_{V}.json")
    eot = tk.token_to_id("<|endoftext|>")
    out = {}
    for split, text in (("train", train_text), ("valid", valid_text)):
        ids = []
        for st in text.split("\n\n"):
            ids += tk.encode(st).ids + [eot]
        arr = np.array(ids, dtype=np.uint16)
        arr.tofile(f"data/{V}_{split}.bin")
        out[split] = int(len(arr))
    enc = tk.encode(SAMPLE)
    res["sizes"][str(V)] = {"train_tokens": out["train"], "valid_tokens": out["valid"],
                            "chars_per_token": len(valid_text) / out["valid"], "embedding_params_d128": V * 128,
                            "sample_tokens": [tk.decode([i]) for i in enc.ids], "sample_count": len(enc.ids)}
    r = res["sizes"][str(V)]
    print(f"V {V:5d}: {r['chars_per_token']:.2f} characters per token; test set {out['valid']:,} tokens; "
          f"embedding {V * 128:,} parameters at width 128; sample in {len(enc.ids)} tokens: {r['sample_tokens']}", flush=True)
json.dump(res, open("tok.json", "w"), indent=1, ensure_ascii=False)
