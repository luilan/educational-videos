# Train Your Own LLM, episode 8 · Scaling on a Budget

Bigger model or more data? Nine runs (3 sizes × 3 token budgets) and a fitted scaling law, used to choose the size of
the one-day run of episode 9.

```bash
./run.sh       # 9 runs, ~4 hours with 8 threads
python fit.py  # → fit.json
```

All runs: 4 layers, head size 64, context 256, batch 16 × 256, lr 6e-4, 100 warmup steps, cosine to 10% (each run has
its own full schedule), seed 0. Results (17–18 Dec 2026), final test loss:

| parameters (width) | 4.1M tokens | 8.2M tokens | 16.4M tokens | tokens/s |
|---|---|---|---|---|
| 4.27M (256) | 2.996 | 2.543 | 2.170 | ~10,850 |
| 8.77M (384) | 2.746 | 2.331 | 2.003 | ~6,700 |
| 14.84M (512) | 2.597 | 2.203 | 1.914 | ~4,000 |

- Equal compute (C = 6ND ≈ 3.7–4.3 × 10¹⁴): 4.27M × 16.4M tokens 2.170; 8.77M × 8.2M 2.331; 14.84M × 4.1M 2.597.
- Fit L = E + A/N^α + B/D^β (N = all parameters, D = tokens): E 0.113, A 247, α 0.368, B 412, β 0.352; RMS error
  0.024 over the 9 runs. The floor E is poorly determined by 9 points.
- Speed fit: tokens/s = 1.99 × 10⁹ × N^−0.792.
- One day (86,400 s) predicted loss: 2.0M params 1.537; 8.2M 1.165; 16.5M 1.077; 23.5M 1.054; 37.5M 1.041 (best,
  172M tokens, 5 per parameter); 47.5M 1.043. Extrapolates 10–20× beyond the measured token counts.
- Chosen for episode 9: width 640, 4 layers, 10 heads (22.5M parameters, measured 2,980 tokens/s).
