# Train Your Own LLM, episode 9 · The Big Run

The model size chosen in episode 8, trained for one day on the full cleaned TinyStories (4,096-piece tokenizer).

```bash
./run.sh      # ~25 hours with 8 threads; safe to stop and rerun (resumes from checkpoint.pt)
```

Model: width 640, 4 layers, 10 heads, context 256 (22,480,640 parameters). Same recipe as episode 6: AdamW (0.9, 0.95;
weight decay 0.1 on matrices), learning rate 6e-4 with 1,000 warmup steps and cosine decay to 10%, clipping at 1.0,
batch 16 × 256. 62,000 steps = 253,952,000 tokens (47% of the 546M training tokens, 11.3 per parameter).

Results (18–19 Dec 2026, `run_2026-12-18.txt`, `run_big.json`):

- 89,958 s (25.0 hours). Median 1.39 s per step (~2,950 tokens/s) with the machine to itself; 2.17–2.29 s per step
  during the first 2,000 steps, while other jobs shared the CPU.
- Test loss: 8.44 (step 0) → 1.925 (5,000) → 1.767 (10,000) → 1.626 (20,000) → 1.534 (30,000) → 1.458 (40,000) →
  1.403 (50,000) → 1.356 (60,000) → 1.360 (62,000). Still falling at the end of the schedule.
- Episode 6's 44-minute run (12.3M parameters, 12.3M tokens) ended at 2.106.
- Episode 8's fitted law predicted 1.059 for N = 22.48M and D = 254M; the run reached 1.36. The fit was made on runs of
  at most 16.4M tokens, so this extrapolates about 15× in data.
- A checkpoint (model, optimiser, random state, log, step) is written every 1,000 steps (~23 minutes); `--resume`
  restarts from it. Samples (prompt "Once upon a time", temperature 0.8, top-50) every 5,000 steps are in `run_big.json`.

The weights (`model_big.pt`, 90 MB, and `checkpoint.pt`) are not in the repository; rerun `./run.sh` to make them.
