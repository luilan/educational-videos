# Math for Machine Learning, Properly · episode 2 · Matrices as Maps

A matrix is a map on space. `maps.py` applies four 2×2 matrices to the unit square (determinant = area factor, rank),
checks that composing maps is multiplying matrices (and that order matters), then looks at GPT-2 small's first-layer
attention: each head compares tokens through W_Q·W_Kᵀ, a 768×768 matrix of rank at most 64.

```bash
pip install -r requirements.txt
python maps.py           # under a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- shear [[1,1],[0,1]] det 1 · rotate 90° [[0,−1],[1,0]] det 1 · stretch [[2,0],[0,1.5]] det 3 ·
  squash [[1,2],[0.5,1]] det 0, rank 1.
- x = (1, 2): rotate → (−2, 1), shear → (−1, 1) = (AB)x with AB = [[1,−1],[1,0]]; BA = [[0,−1],[1,1]] ≠ AB.
- Layer 0, all 12 heads: W_Q·W_Kᵀ has rank exactly 64.
- A head's 64 key directions hold 9.5–15.3% of the (layer-normed, centred) token embeddings' variation, average 12.0%;
  64 random directions hold 8.3% (= 64/768).
- The 12 heads' key directions together: rank 766 of 768 (smallest singular value 1.5e-6 of the largest).
