# Interpretability, Hands-On, episode 6 · Superposition in a Toy Model

A reproduction, at small scale, of the toy model of Elhage et al. ("Toy Models of Superposition", Anthropic, arXiv
2209.10652, Sept 2022): n features compressed into m < n dimensions and reconstructed, x' = ReLU(Wᵀ W x + b). Each
feature is 0 with probability S (the sparsity), otherwise uniform in [0, 1]; feature i has importance 0.7^i in the
loss Σ I_i (x_i − x'_i)². Adam, 6,000 steps of 1,024 samples; best of 4 seeds (2 for 20 → 5).

```bash
pip install -r requirements.txt
python toy.py      # ~2 min on a CPU → toy.json
```

Results (2026-12-02). Five features in two dimensions (a feature counts as represented if ‖W_i‖ > 0.5):

| Sparsity | Represented | Geometry (angle of each represented feature) | Mean bias |
|---|---|---|---|
| 0 | 2 (the 2 most important) | 276°, 186°: at right angles | 0.30 |
| 0.7 | 4 | 309°, 38°, 128°, 219°: two antipodal pairs at right angles | 0.05 |
| 0.9 | 4 | 306°, 36°, 126°, 216° | 0.01 |
| 0.97 | 5 | 341°, 58°, 133°, 266°, 201°: a pentagon (≈72° apart) | −0.22 |
| 0.99 | 5 | 318°, 34°, 108°, 245°, 177° | −0.25 |

Twenty features in five dimensions, features represented per dimension: 1.0 (S = 0), 1.4 (0.5), 2.0 (0.8-0.95),
2.2 (0.98-0.99), 2.4 (0.995).

- Dense features: the model keeps the most important ones, orthogonal, like principal components.
- Sparse features share dimensions: antipodal pairs first (a feature pointing the other way comes out negative and the
  ReLU removes it), then a pentagon whose small overlaps are filtered by a negative bias.
