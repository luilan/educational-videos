# Math for Machine Learning, Properly · episode 1 · Bases and Dimension

How many independent directions does a set of vectors use? `bases.py` works a 3-vector example by hand, then measures
GPT-2 small's 50,257 token embeddings (768 numbers each) with the SVD and compares them with random vectors.

```bash
pip install -r requirements.txt
python bases.py          # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- (1, 0, 1), (0, 1, 1), (1, 1, 2): rank 2, singular values 3, 1, 0.
- GPT-2 embeddings: rank 768. Directions for 50 / 90 / 99% of the variation: 182 / 558 / 712 (random vectors of the
  same shape: 344 / 674 / 759). Participation ratio 427.7 vs 756.4.
- The average embedding is 0.518 times as long as the average embedding length: a shared offset.
- ' cat' is token 3797; its first four numbers are 0.010, 0.037, 0.164, −0.219.
