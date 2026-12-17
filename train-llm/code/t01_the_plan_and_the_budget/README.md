# Train Your Own LLM, episode 1 · The Plan and the Budget

What can one CPU server train? `budget.py` times real training steps (AdamW, batch 16 × 256 tokens) of the series'
model (`../tinyllm/model.py`) at four sizes on 8 of our 16 threads, and turns the speed into a budget using
compute ≈ 6 × parameters × tokens.

```bash
pip install -r requirements.txt
python budget.py         # ~5 minutes; writes results.json
```

Results (17 Dec 2026, `run_2026-12-17.txt`; vocabulary 4,096, context 256):

| model | width × layers | parameters (non-embedding) | tokens/s | GFLOP/s (6N × tokens/s) | tokens in one day | tokens per parameter per day | hours to 20 tokens/param |
|---|---|---|---|---|---|---|---|
| tiny | 128 × 4 | 1.4M (0.8M) | 21,162 | 172 | 1,828M | 1,354 | 0.4 |
| small | 256 × 6 | 5.9M (4.7M) | 8,031 | 282 | 694M | 119 | 4.0 |
| medium | 384 × 8 | 15.9M (14.2M) | 4,027 | 383 | 348M | 22 | 21.9 |
| large | 512 × 10 | 33.8M (31.5M) | 1,964 | 398 | 170M | 5 | 95.5 |

6N × tokens/s ignores attention's own arithmetic, so the operation counts are approximate. The plan: a model of about
16M parameters trained for about a day (~3.3 × 10¹⁶ operations, ~10 million times less than GPT-3's 6 × 175B × 300B
≈ 3 × 10²³), on TinyStories.
