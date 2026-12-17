# Train Your Own LLM, episode 7 · When Training Goes Wrong

Five broken runs and a healthy one, same model and data as episode 6 (width 384, 6 layers, 12.3M parameters), 600
steps of 16 × 256 tokens each, training loss and gradient norm logged every step.

```bash
./run.sh      # 6 runs, ~13 minutes each with 8 threads
```

Results (17–18 Dec 2026):

| run | settings | test loss at step 600 | notes |
|---|---|---|---|
| healthy | lr 6e-4, warmup 100, clip 1 | 3.09 | largest gradient norm 8.2 (step 0) |
| learning rate ×10 | lr 6e-3 | 3.14 | clipping and Adam absorb it |
| learning rate ×50 | lr 3e-2 | 4.72 | stalls; gradient norm up to 65 |
| no warmup, no clipping | lr 3e-3, warmup 0, clip off | 3.95 | training loss 8.40 → 6.11 in 4 steps, then a plateau around 6 for ~30 steps |
| bad initialisation | all weight matrices N(0, 1²) instead of 0.02² | 13.27 | first loss 67.8 (healthy 8.40); gradient norm up to 571,447 |
| data-loading bug | targets = inputs (not shifted) | 19.78 | training loss → 0.0015; test loss rises from 8.40, worse than random guessing (ln 4096 = 8.32) |
