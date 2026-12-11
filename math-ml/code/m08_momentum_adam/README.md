# Math for Machine Learning, Properly · episode 8 · Momentum and Adam

Momentum averages gradients; Adam also scales each weight's step by its own gradient size. `opt.py` compares them on
a quadratic bowl with condition number 100, writes Adam out by hand and checks it against `torch.optim.Adam`, and
trains a small character model of Tiny Shakespeare with each optimiser at its best learning rate.

```bash
pip install -r requirements.txt
python opt.py            # ~25 minutes on a CPU (the learning-rate sweeps); writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- Bowl with curvatures 1 and 0.01, start (1, 10), steps to cut the loss 10⁶×: gradient descent (best step 1.98) 346;
  heavy-ball momentum (best lr 3.306, β 0.669) 56; momentum β 0.9, lr 0.1: 598; Adam lr 0.3 / 0.1 / 0.03: 122 / 261
  / 977.
- Adam by hand vs torch.optim.Adam on a small network: largest parameter difference 9.1e-6 after 200 steps (float32).
  With bias correction the first step moves every weight by exactly lr (0.01); without it, by 3.16 × lr.
- Character model (3 previous characters → next, 200,000 training examples), 300 full-batch steps, held-out loss:
  SGD 2.523 / 2.288 / 2.221 / 27.3 at lr 0.3 / 1 / 3 / 10; momentum (0.9) 2.538 / 2.290 / 2.181 / 2.151 at lr 0.03 /
  0.1 / 0.3 / 1; Adam 2.350 / 2.197 / 2.261 / 2.300 at lr 0.001 / 0.003 / 0.01 / 0.03. Best: momentum 2.151, Adam
  2.197, SGD 2.221.
