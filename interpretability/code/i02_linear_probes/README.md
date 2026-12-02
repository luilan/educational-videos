# Interpretability, Hands-On, episode 2 · Linear Probes

Probes on the adder of episode 1: the residual stream at the "=" position (where the adder writes its first digit),
before layer 1, after layer 1 and after layer 2, for the 7,100 training sums (probe training) and the 1,000 test sums
(scores). Properties: the **carry** (a's units + b's units ≥ 10), the **first answer digit**, **a's units digit**, and
a **control task** (Hewitt & Liang 2019): a random but fixed label for each of the 100 (a units, b units) pairs, with
the carry's balance (45 of 100 pairs), which the model never computed. Linear probes (logistic regression) and MLP
probes (one hidden layer of 256).

```bash
pip install -r requirements.txt
cp ../i01_opening_the_box/adder.pt .     # the model of episode 1 (or run adder.py, ~5 min)
python probes.py                          # ~2 min on a CPU → probes.json
```

Results (2026-12-02), test accuracy:

| Probe | Property | Before layer 1 | After layer 1 | After layer 2 | Majority class |
|---|---|---|---|---|---|
| linear | carry | 55.4% | **100%** | 99.9% | 55.4% |
| linear | first digit | 60.7% | 93.5% | 100% | 60.7% |
| linear | a's units digit | 8.0% | 92.3% | 78.6% | 11.4% |
| linear | control (random label) | 54.6% | 67.3% | 70.2% | 54.6% |
| MLP | carry | 55.4% | 100% | 100% | |
| MLP | control (random label) | 54.6% | **98.5%** | 78.8% | |

- The carry is linearly decodable after layer 1, not before: by then it is a direction in the residual stream.
- The first digit is 93.5% decodable after layer 1, while episode 1's readout through the output layer gave 11.4%.
- Selectivity (property − control) after layer 1: linear 33 points; MLP 1.5 points. The MLP probe learns the random
  task itself, so its success does not show what the model computed.
