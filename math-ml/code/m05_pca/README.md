# Math for Machine Learning, Properly · episode 5 · PCA

The directions of largest variance are the eigenvectors of the covariance, which are the right singular vectors of
the centred data. `pca.py` checks this on a 2-D cloud and on GPT-2 small's embeddings, maps 40 words in two
dimensions, and runs PCA on GPT-2's layer-6 activations over a Shakespeare excerpt (`eval_text.txt`).

```bash
pip install -r requirements.txt
python pca.py            # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- 200-point cloud: covariance [[2.914, 1.535], [1.535, 1.288]], eigenvalues 3.837 and 0.364, PC1 at 31.0°, shares
  91.3% / 8.7%.
- GPT-2 embeddings: covariance eigenvalues 0.21092, 0.09588, 0.08350 = σ²/n of the centred matrix (largest
  difference 4e-16).
- 40 words (numbers, colours, days/months, countries): the top 2 directions hold 33.5% of their variation; every word
  is nearest its own group's centre in 2-D (40/40, leave-one-out).
- Layer-6 residual stream, 3,584 tokens: PC1 holds 89.6% of the variance because the first token of each window is
  ~35× longer (3,053 vs 87). Without position 0: PC1 6.3%, top 10 30.0%; PC1 puts line breaks at one end and words
  like "senators", "misery", "malice" at the other.
