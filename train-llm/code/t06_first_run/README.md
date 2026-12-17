# Train Your Own LLM, episode 6 · The First Training Run

Sanity checks, then the first real run of the series' model on the full cleaned TinyStories (4,096-piece tokenizer).

```bash
./run.sh      # overfit check (~5 min) + 3,000-step run (~45 min with 8 threads)
```

Model: width 384, 6 layers, 6 heads, context 256 (12,318,720 parameters). AdamW (0.9, 0.95; weight decay 0.1 on
matrices), learning rate 6e-4 with 100 warmup steps and cosine decay to 10%, gradient clipping at 1.0, batch 16 × 256.

Results (17 Dec 2026, `run_2026-12-17.txt`):

- Starting test loss 8.400 (uniform guessing over 4,096 tokens: ln 4096 = 8.318).
- Overfitting one fixed batch (lr 1e-3, 20 warmup steps): its loss falls 8.40 → 2.18 (step 30) → 0.016 (step 60) →
  0.0004 (step 299); test loss meanwhile 8.40 → 7.79 (step 100) → 9.53 (step 300).
- The real run: test loss 8.40 → 3.12 (step 500) → 2.68 (1,000) → 2.26 (2,000) → 2.106 (3,000); 12.3M tokens in
  2,661 s (44 min). Gradient norm before clipping ~1.0–1.2 after the first 100 steps (clipping active).
- Samples (prompt "Once upon a time", temperature 0.8, top-50, seed 0) every 250 steps are in `run_first.json`.
