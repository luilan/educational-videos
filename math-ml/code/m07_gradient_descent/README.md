# Math for Machine Learning, Properly · episode 7 · Gradient Descent, Properly

How the step size and the curvature decide whether gradient descent converges, and how fast. `gd.py` runs gradient
descent on a 1-D parabola, on quadratic bowls with condition numbers 1, 10 and 100, sweeps the step size, and fits a
real least-squares problem (each GPT-2 token's length in characters from its embedding) right at the stability limit.

```bash
pip install -r requirements.txt
python gd.py             # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- f = ½x²: each step multiplies x by (1 − lr): lr 0.5 halves, 1 lands in one step, 1.9 flips and shrinks (×−0.9),
  2.1 flips and grows (×−1.1).
- Bowls with curvatures 1 and 1/κ, best fixed step 2/(1 + 1/κ), loss cut 10⁶×: κ = 1: 1 step; κ = 10: 35; κ = 100: 346
  (with lr 1: 1, 55, 458).
- κ = 10 sweep: 569 steps at lr 0.1, 55 at 1.0, 31 at 1.7, 66 at 1.9, never at 2.0 and above.
- Least squares, 50,257 tokens × 769 features (embedding + bias): λmax(XᵀX/n) = 5.293, λmin = 1.55e-7 (condition
  3.4e7), largest stable step 2/λmax = 0.3778. Loss 24.43 at zero, best 1.107. At 0.99× the limit: 1.174 after 1000
  steps; at 1.01×: 1,052 after 100 steps, diverging.
