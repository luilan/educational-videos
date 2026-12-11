# Math for Machine Learning, Properly · episode 14 · High Dimensions

In many dimensions random directions are nearly perpendicular, lengths concentrate, and far more nearly-perpendicular
directions fit than there are dimensions. `hd.py` measures all three with random vectors and compares GPT-2 small's
token embeddings.

```bash
pip install -r requirements.txt
python hd.py             # a minute or two on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- Cosine between random Gaussian directions, spread (1/√d): d = 2: 0.705 (0.707); 10: 0.316; 100: 0.100; 768: 0.0360
  (0.0361); 10,000: 0.0100. Share of pairs with |cos| < 0.1: 6.3%, 22.8%, 67.9%, 99.5%, 100%.
- Length/√d: 0.888 ± 0.464 (d = 2), 0.977 ± 0.220, 0.997 ± 0.070, 0.999 ± 0.026 (768), 1.000 ± 0.007. Volume in a
  ball's outer 1% shell: 1.99%, 9.56%, 63.4%, 99.96% for d = 2, 10, 100, 768.
- GPT-2 token embeddings, 200,000 random pairs: raw cosine 0.268 ± 0.053; average vector removed 0.000 ± 0.049
  (random 768-d: ± 0.036). Centred: cat·dog 0.489, king·queen 0.569, Monday·Tuesday 0.864, cat·Tuesday 0.059,
  " the"·" The" 0.745.
- N random unit directions in 768-d, closest pair: N = 768: |cos| 0.162 (80.7°); 10,000: 0.195 (78.7°); 50,257:
  0.216 (77.5°).
