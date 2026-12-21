"""Write a story with our own small language model, on any laptop.

    pip install -r requirements.txt
    python chat.py --model tinystories-22m.pt --words dragon, cookie, brave

Download the model file from the GitHub release train-llm-v1 (see README.md); the tokenizer is in this repository.
"""
import argparse
from pathlib import Path

import torch
import torch.nn.functional as F
from tokenizers import Tokenizer

HERE = Path(__file__).parent
import sys
sys.path.insert(0, str(HERE.parent / "tinyllm"))
from finetune import FMT, load  # noqa: E402
from fastgen import generate_cached  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--tokenizer", default=str(HERE.parent / "t04_tokenizer" / "tok_4096.json"))
ap.add_argument("--words", nargs="*", default=None, help="words the story must use")
ap.add_argument("--start", default="Once upon a time", help="without --words: how the story begins")
ap.add_argument("--temperature", type=float, default=0.8)
ap.add_argument("--seed", type=int, default=None)
a = ap.parse_args()
if a.seed is not None:
    torch.manual_seed(a.seed)
tk = Tokenizer.from_file(a.tokenizer); eot = tk.token_to_id("<|endoftext|>")
m, cfg = load(a.model); m.eval()
if a.words:
    words = [w.strip(",") for w in " ".join(a.words).replace(",", " ").split()]
    prompt = [eot] + tk.encode(FMT.format(prompt=f"Write a story that uses the words: {', '.join(words)}.")).ids
    prefix = ""
else:
    prompt = [eot] + tk.encode(a.start).ids
    prefix = a.start
ids = generate_cached(m, prompt, cfg["ctx"] - len(prompt), temperature=a.temperature, eot=eot)
print(prefix + tk.decode(ids).rstrip())
