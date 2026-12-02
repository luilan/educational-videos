# Interpretability, Hands-On, episode 4 · Activation Patching

Causal tracing (Meng et al. 2022) on Qwen2.5-0.5B-Instruct. Clean prompt "The capital of France is" (→ " Paris"),
corrupted prompt "The capital of Germany is" (→ " Berlin"); 23 pairs of countries whose names are single tokens (each
country paired with the next in the list). Run the corrupted prompt, overwrite one activation with its value from the
clean run, and measure the recovery of the logit difference LD = logit(clean answer) − logit(corrupted answer):
recovery = (LD_patched − LD_corrupted) / (LD_clean − LD_corrupted).

```bash
pip install -r requirements.txt
python patching.py 6      # ~50 min on a shared CPU → patching.json
```

Results (2026-12-02), mean recovery over the 23 pairs (layers numbered from 1; "embedding" = before layer 1):

| Residual stream | embedding | layer 6 | 12 | 17 | 18 | 21 | 22 | 24 |
|---|---|---|---|---|---|---|---|---|
| country's position (" France") | 1.00 | 1.04 | 0.97 | 0.94 | 0.87 | 0.75 | 0.00 | 0.00 |
| last position (" is") | 0.00 | −0.05 | 0.03 | 0.05 | 0.15 | 0.30 | 1.01 | 1.00 |
| "The", " capital", " of" | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

- **One attention block moves the answer**: patching only the attention output at the last position restores 0.75 at
  layer 22 and ≤ 0.12 at every other layer.
- **The lookup is spread out**: patching one MLP output at the country's position restores 1.01 at layer 1 (that MLP
  largely rewrites the token itself), then at most 0.30 (layer 5) and 0.19 (layer 17); every other layer ≤ 0.11.
- Positions whose words are the same in both prompts restore 0, as they must (nothing before them differs).
- Values slightly above 1 are overshoot (the patched run prefers Paris a little more than the clean run); the video
  shows them as 100%.
