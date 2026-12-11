# Math for Machine Learning, Properly · episode 3 · Eigenvectors

The directions a matrix only stretches. `eigen.py` works a 2×2 example and power iteration by hand, pushes a vector
through 50 random layers at three scales, checks rotations and Qwen2.5-0.5B's rotary position embeddings (config only),
and runs power iteration on the covariance of GPT-2 small's token embeddings.

```bash
pip install -r requirements.txt
python eigen.py          # under a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- [[2, 1], [1, 2]]: eigenvalues 3 (vector (1, 1)) and 1 (vector (1, −1)); (1, 0) → (2, 1), turned.
- Power iteration from (1, 0): angle to (1, 1) 45°, 18.43°, 6.34°, 2.12°, 0.71°, … (tangent ÷ 3 per step).
- 50 random 768×768 layers, entries s/√768: length after 50 layers 0.00454 (s = 0.9), 0.88 (1.0), 103 (1.1).
- Rotation by 30°: eigenvalues 0.866 ± 0.5i, size 1.
- Qwen2.5-0.5B RoPE: head size 64 → 32 pairs, rope_theta 1e6, periods 6.28 to 4.08 million tokens. Score for positions
  (5, 2), (103, 100), (1003, 1000): 4.40925 each; lengths unchanged.
- GPT-2 embedding covariance: top eigenvalue 0.21092, second 0.09588 (ratio 0.455); power iteration within 1e-6
  after 10 steps.
