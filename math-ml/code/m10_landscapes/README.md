# Math for Machine Learning, Properly · episode 10 · Landscapes and Minima

The loss of a network as a landscape, explored along straight lines between weight vectors. `land.py` trains a small
character-level model (previous 3 characters → next, 15,697 weights) on Tiny Shakespeare several times and measures
the held-out loss along the line between pairs of runs.

```bash
pip install -r requirements.txt
python land.py           # a few minutes on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`). All runs: Adam, lr 3e-3, minibatches of 512, 1500 steps; held-out
loss 4.24 at initialisation, about 2.15 after training (uniform guess 4.17).

| line | ends | highest on the line | barrier |
|---|---|---|---|
| initialisation → trained | 4.237 / 2.148 | (start) | falls to 2.14 at 0.9, 2.15 at the end |
| two different initialisations | 2.148 / 2.146 | 3.184 | 1.037 |
| same initialisation, different minibatch order | 2.148 / 2.163 | 2.179 | 0.023 |
| shared first 300 steps, then different order | 2.148 / 2.150 | 2.150 (midpoint 2.134) | 0.001 |
| different initialisations, hidden units of B reordered to match A | 2.148 / 2.146 | 3.063 | 0.916 |

Reordering hidden units leaves B's function unchanged (loss difference 0), but here it barely lowers the barrier:
the matched units correlate only 0.375 on average, and the 16-dimensional character embeddings, which a permutation
of hidden units cannot align, differ between the runs too.
