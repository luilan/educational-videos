# Interpretability, Hands-On, episode 5 · Attribution Patching

Estimate every activation patch of episode 4 at once. For a site with activation a, attribution patching (a first-order
Taylor estimate) predicts the change in the logit difference from patching in the clean value:
ΔLD ≈ (a_clean − a_corrupt) · ∂LD/∂a, with the gradient taken once on the corrupted run. Same 23 pairs and model
(Qwen2.5-0.5B-Instruct) as episode 4; `real_patching.json` is episode 4's `patching.json`.

```bash
pip install -r requirements.txt
python attribution.py 12      # ~20 s on a CPU → attribution.json
```

Results (2026-12-02):

- **Cost**: 69 forward passes (clean, corrupted with gradient, and the pair check, × 23 pairs) and 23 backward passes,
  21 seconds, against 2,921 forward passes for episode 4's residual-stream map alone.
- **Agreement**: correlation between estimated and real recovery: 0.96 over all 125 residual-stream sites (25 × 5),
  0.998 for the attention outputs at the last position (24 layers), 0.96 for the MLP outputs at the country's position.
- **Where it fails**: the largest effects are underestimated. At the country's position the real recovery is
  1.00-1.05 from the embedding to layer 10; the estimate is 0.29 at the embedding, 0.52 at layer 5 and 0.64-0.73 up
  to layer 21. The first MLP at the country: real 1.01, estimate 0.36. A gradient is a local slope; swapping a whole
  word moves the activation far from where it was taken.
- **Ranking holds**: layer 22's attention output at the last position stands out in both (estimate 0.63, real 0.75);
  the last position from layer 22 on: estimate 0.90-0.94, real 1.00-1.01.
