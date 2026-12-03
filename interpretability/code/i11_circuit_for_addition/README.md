# Interpretability, Hands-On, episode 11 · A Circuit for Addition

Which parts of the adder from episode 1 (tiny_gpt, 2 layers, 4 heads per layer, 256 MLP neurons per layer, trained on
two-digit sums) does addition actually use? Removing a part = **mean ablation**: its output is replaced by its average
over the 7,100 training sums, per position. Accuracy = the whole answer right, on the 1,000 held-out test sums.

```bash
pip install -r requirements.txt
python adder.py       # optional: retrain the model (~5 min); adder.pt is included
python circuit.py     # ~1 min → circuit.json (single heads and neurons, greedy circuit, random circuits, attention)
python mask.py        # ~5 min → mask.json (whole MLPs, learned neuron gates)
python carry.py       # ~1 min → carry.json (how many neurons hold the carry)
```

Results (2026-12-03). The intact model: 1,000 of 1,000 test sums right.

**Heads, one at a time** (accuracy left; where the head looks from "=", where the first answer digit is predicted):

| Head | L1H0 | L1H1 | L1H2 | L1H3 | L2H0 | L2H1 | L2H2 | L2H3 |
|---|---|---|---|---|---|---|---|---|
| Accuracy | 29.5% | 16.7% | 71.4% | **98.4%** | 43.1% | 21.2% | 36.4% | 45.7% |
| Looks at | both units | both tens, "+" | both tens | mixed | both tens | both tens, "+" | both units | both tens |

Seven of the eight heads are essential; each attends to a matching pair of digits (e.g. L1H0: a's units 0.42, b's
units 0.46).

**Neurons, one at a time:** none matters; the worst (L2N144) leaves 99.2%. Whole MLP mean-ablated: layer 1 8.4%,
layer 2 0%. Everything ablated: 0%.

**Circuits** (all 8 heads kept):

| Method | Neurons kept (layer 1 + 2) | Test accuracy | Random neurons, same counts (mean / best of 20) |
|---|---|---|---|
| Greedy: remove least important first while accuracy ≥ 95% on 1,000 training sums | 157 + 176 = 333 | 92.2% | 41.4% / 62.7% |
| Learned gates, λ = 0.02 | 129 + 125 = 254 | 98.5% | 6.2% / 25.4% |
| **Learned gates, λ = 0.05** | 110 + 108 = **218** | **96.9%** | 2.1% / 8.2% |
| Learned gates, λ = 0.1 | 95 + 91 = 186 | 81.5% | 0.6% / 2.1% |
| Learned gates, λ = 0.2 | 76 + 75 = 151 | 77.3% | 0.6% / 2.9% |

Greedy order: by single-ablation accuracy; most neurons tie at 100%, and ties keep index order, which is why the
greedy circuit drops the low-numbered layer-1 neurons first.

Learned gates: one sigmoid gate per neuron, neuron' = mean + gate·(neuron − mean), trained 1,500 steps on the training
sums with loss = cross-entropy + λ·10·mean(gate), then thresholded at 0.5 and tested as hard mean ablations.

**The carry** (a's units + b's units ≥ 10; 55.4% of test sums have none). Logistic-regression probes on layer-1 neuron
activations at "=", test accuracy:

| Neurons read | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 256 |
|---|---|---|---|---|---|---|---|---|
| Best-separating first | **88.8%** | 91.8% | 95.9% | 97.1% | 97.8% | 98.3% | 98.5% | 99.2% |
| Random (mean of 10) | 58.8% | 62.1% | 85.4% | **94.0%** | 97.1% | 98.3% | 98.6% | 99.2% |

The best single carry neuron (L1N178, 1.5 standard deviations apart) can be ablated with no effect (still 100% on
sums with and without a carry). The carry is spread across many neurons, as episode 2's probe on the residual stream
suggested.
