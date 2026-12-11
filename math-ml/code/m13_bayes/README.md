# Math for Machine Learning, Properly · episode 13 · Bayes' Rule

posterior ∝ prior × likelihood. `bayes.py` applies it to a coin (Beta prior), to character bigrams (a Dirichlet prior
= add-α smoothing) and to least squares (a Gaussian prior on the weights = ridge regression = weight decay), and
checks that gradient descent with weight decay lands on the closed-form MAP weights.

```bash
pip install -r requirements.txt
python bayes.py          # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- Coin, 3 heads in 3: maximum likelihood p = 1; prior Beta(2, 2) → posterior Beta(5, 2): MAP 0.8, mean 0.714.
- Bigrams (Tiny Shakespeare, 90/10 split), held-out loss for add-α: 0.001: 2.4913, 0.01: 2.4875, 0.1: 2.4838,
  0.5: 2.4820, 1: 2.4819, 2: 2.4829, 5: 2.4877.
- Token length from GPT-2 embeddings, 1,000 training tokens, 10,000 test tokens, 768 weights (centred): test MSE
  for λ = 0, 1e-4, 1e-3, 1e-2, 3e-2, 0.1, 1: 8.19, 6.97, 4.57, 3.65, 4.11, 5.49, 8.19 (training MSE 0.29 → 6.41;
  weight norm 378 → 0.6). Predicting the mean: 8.87. Gradient descent with weight decay 0.01 (20,000 steps) matches
  the closed form to 6.3e-15.
