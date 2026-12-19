"""Instruction tuning, part 2: does the model follow "use these three words"?

    python evaluate.py MODEL.pt [OUT.json]   # 300 test prompts, ~10 minutes

Each test prompt is formatted exactly as in training ("Instruction: ...\\nStory:") and the model writes up to 200
tokens (temperature 0.8, top-50, seed per prompt). Score: the share of the 3 required words that appear in the story
(as whole words, any case), the share of prompts with all 3, and the story length. The base model gets the same prompt;
it was never shown this format.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import torch
from tokenizers import Tokenizer

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from finetune import FMT, load  # noqa: E402
from fastgen import generate_cached  # noqa: E402

torch.set_num_threads(12)
m, cfg = load(sys.argv[1]); m.eval()
OUT = sys.argv[2] if len(sys.argv) > 2 else "eval.json"
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json")); eot = tk.token_to_id("<|endoftext|>")
rows = [json.loads(l) for l in open(HERE / "data/test.jsonl")]
res = []
for i, r in enumerate(rows):
    torch.manual_seed(i)
    p = [eot] + tk.encode(FMT.format(prompt=r["prompt"])).ids
    out = generate_cached(m, p, 200, temperature=0.8, top_k=50, eot=eot)
    story = tk.decode(out)
    used = [bool(re.search(rf"\b{re.escape(w)}\b", story, re.I)) for w in r["words"]]
    res.append({"prompt": r["prompt"], "words": r["words"], "used": used, "story": story})
share = float(np.mean([u for x in res for u in x["used"]]))
all3 = float(np.mean([all(x["used"]) for x in res]))
length = float(np.mean([len(x["story"].split()) for x in res]))
print(f"{sys.argv[1]}: required words used {share * 100:.1f}%, all three {all3 * 100:.1f}%, mean length {length:.0f} words")
json.dump({"model": sys.argv[1], "word_share": share, "all_three": all3, "mean_words": length, "examples": res[:10], "all": res},
          open(OUT, "w"), indent=1)
