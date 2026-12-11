# Math for Machine Learning, Properly · episode 15 · Entropy and Cross-Entropy

Entropy is average surprise in bits; cross-entropy is the average surprise of a model's predictions; and a better
predictor is a better compressor. `ent.py` measures the cross-entropy of several character models and of GPT-2 small
on held-out Tiny Shakespeare, in bits per character, and compares general-purpose compressors on the same text.

```bash
pip install -r requirements.txt
python ent.py            # a few minutes on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`), held-out last 10% of Tiny Shakespeare (111,540 characters):

- Entropy: fair coin 1 bit, 90/10 coin 0.469, die 2.585.
- Bits per character: uniform over 65 characters 6.022; character frequencies (add-one) 4.829; previous character
  3.581; previous two characters 2.984; GPT-2 small 1.864 (5.773 bits per token, 3.09 characters per token, 36,059
  tokens, windows of 1024 tokens).
- Compressors on the same text: gzip 3.191, xz 2.943, bzip2 2.635 bits per character. (They start from nothing; the
  models were fitted on the other 90%, or in GPT-2's case on WebText, and their own size is not counted.)
