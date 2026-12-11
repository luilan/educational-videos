# Math for Machine Learning, Properly · episode 9 · Curvature and the Hessian

Second derivatives, the Hessian, and its top eigenvalue (the sharpness). `hess.py` works a 2-D example, checks
Hessian-vector products against a full Hessian, finds the top eigenvalue of a character-level model by power iteration
on Hessian-vector products, and tracks it during full-batch gradient descent at three learning rates.

```bash
pip install -r requirements.txt
python hess.py           # ~25 minutes on a CPU (6 threads); writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- f = x² + 3xy + 5y²: Hessian [[2, 3], [3, 10]], eigenvalues 11 and 1; top direction (0.316, 0.949).
- 247-weight tanh network: HVP vs the full Hessian (61,009 entries) differ by at most 7.8e-16. The full Hessian at a
  random point has 120 negative eigenvalues (top eigenvalue 3.62).
- Character model (previous 3 characters → next; 15,697 weights; 20,000 examples of Tiny Shakespeare): sharpness at
  initialisation 0.310.
- Full-batch gradient descent, 1000 steps, sharpness every 50 steps (power iteration, 50 iterations at step 0 then 8
  warm-started):
  - lr 1.0 (limit 2/lr = 2): 0.31 → 2.72 at step 100, then 2.13–2.31; loss 4.237 → 1.502.
  - lr 2.0 (limit 1): 1.15–1.53 from step 100 on; loss → 1.347.
  - lr 0.5 (limit 4): rising steadily, 3.53 at step 1000; loss → 1.703.
  The sharpness rises until it reaches roughly 2/lr and then hovers near it ("edge of stability", Cohen et al. 2021);
  at lr 2 it stays somewhat above the limit while the loss still falls.
