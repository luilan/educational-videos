"""Check that the KV-cache generator gives exactly the same tokens as plain generation (greedy, 200 tokens).

    python check_cache.py MODEL.pt
"""
import sys
from pathlib import Path

import torch
from tokenizers import Tokenizer

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from fastgen import generate_cached  # noqa: E402
from finetune import load  # noqa: E402

torch.set_num_threads(4)
m, cfg = load(sys.argv[1]); m.eval()
tk = Tokenizer.from_file(str(HERE.parent / "t04_tokenizer" / "tok_4096.json")); eot = tk.token_to_id("<|endoftext|>")
for text in ("Once upon a time", "Instruction: Write a story that uses the words: dragon, cookie, brave.\nStory:"):
    p = [eot] + tk.encode(text).ids
    with torch.no_grad():
        plain = m.generate(torch.tensor([p]), 200, temperature=1e-6, top_k=1)[0, len(p):].tolist()
    cached = generate_cached(m, p, 200, temperature=1e-6, top_k=1)
    n = min(len(plain), len(cached))
    print(f"{text[:30]!r}: {n} tokens compared, identical: {plain[:n] == cached[:n]}")
