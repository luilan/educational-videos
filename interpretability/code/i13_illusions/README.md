# Interpretability, Hands-On, episode 13 · Interpretability Illusions

Three ways an explanation can look right and be wrong, each reproduced on our own models with the check that exposes it.

```bash
pip install -r requirements.txt
python decodable.py        # ~1 min → decodable.json (the adder of episode 1; adder.pt included)
python lookalike.py        # ~3 min → lookalike.json (retrains episode 10's model)
python gen_corpus.py       # ~10 min → corpus_everyday.json (Qwen writes about 30 everyday topics)
python neurons.py 8        # ~10 min → neurons.json
```

Results (2026-12-03).

## 1. Decodable is not used (amnesic probing, Elazar et al. 2021; iterative nullspace projection, Ravfogel et al. 2020)

Linear probes on the adder's residual stream after layer 1 at "=", trained on the 7,100 training sums, scored on the
1,000 test sums. After each step the probe's direction is projected out of the residual stream after layer 1 (every
position), the probe is retrained, and the adder's accuracy is measured. "First > second" (a > b) is something the sum
does not need; guessing gets 50.3% (carry: 55.4%).

| Directions deleted | Carry: probe / adder | a > b: probe / adder | Random directions: adder (mean of 20) |
|---|---|---|---|
| 0 | 99.0% / 100.0% | 73.9% / 100.0% | 100.0% |
| 1 | 94.2% / 98.5% | 55.4% / 100.0% | 98.4% |
| 2 | 87.5% / 83.1% | 54.6% / 99.7% | 96.1% |
| 3 | 84.4% / 69.3% | 58.7% / 95.7% | 86.7% |
| 4 | 76.7% / 63.4% | 59.3% / 92.1% | 78.2% |
| 5 | 73.9% / 56.6% | 57.4% / 74.3% | 76.4% |
| 6 | 71.3% / 55.2% | 56.0% / 62.9% | 71.4% |

One deleted direction makes a > b unreadable (74% → 55%) and leaves the adder at 100%. Deleting the carry's directions
hurts more than deleting random ones (3 directions: 69.3% vs 86.7%). After the first, the a > b probe reads almost
nothing, and deleting its later directions is about as harmful as deleting random ones.

## 2. Removing parts one at a time (backup and interacting heads; Wang et al. 2022, McGrath et al. 2023)

Episode 10's 2-layer attention-only model, retrained (same seed). Induction score of the layer-2 heads:
L2H1 0.67, L2H2 0.95, L2H3 0.94, L2H4 0.76. Loss on predictable tokens (intact 0.17) with heads removed:

| Removed | Zeroed | Mean-ablated |
|---|---|---|
| L2H1 | 0.20 | 0.22 |
| L2H2 | 1.90 | 1.99 |
| L2H3 | 1.98 | 2.05 |
| L2H4 | 1.05 | 1.10 |
| L2H1+L2H2 | 1.98 | 2.09 |
| L2H1+L2H3 | 2.08 | 2.17 |
| L2H1+L2H4 | 1.41 | 1.36 |
| L2H2+L2H3 | 0.65 | 1.65 |
| L2H2+L2H4 | 3.06 | 3.14 |
| L2H3+L2H4 | 3.28 | 3.32 |
| L2H1+L2H2+L2H3 | 0.60 | 1.83 |
| L2H1+L2H2+L2H4 | 3.24 | 3.32 |
| L2H1+L2H3+L2H4 | 3.48 | 3.52 |
| L2H2+L2H3+L2H4 | 3.48 | 3.71 |
| L2H1+L2H2+L2H3+L2H4 | 4.58 | 4.21 |

- L2H1 looks like an induction head (score 0.67) and removing it barely matters (0.17 → 0.20).
- Removing L2H2 or L2H3 alone raises the loss to about 2; removing both raises it only to 1.65 (mean) or 0.65 (zero).
  Single ablations do not add up, and zero vs mean ablation changes the answer (0.65 vs 1.65).

## 3. What a neuron means depends on the data (Bolukbasi et al., "An Interpretability Illusion for BERT", 2021)

Qwen2.5-0.5B-Instruct, layer 12 MLP neurons. For 200 random neurons, the 10 tokens where each fires most (one per
paragraph) in two random halves of our own episode texts (A1, A2; `corpus.json`) and in Qwen's own text about everyday
topics (B; `corpus_everyday.json`), about 8,351 tokens each.

| | A1 vs A2 | A1 vs B |
|---|---|---|
| Top-10 words shared (mean) | 26.1% | 11.8% |
| Neurons with no top word in common | 11.5% | 45.5% |

Neuron 2554: on our texts its top words are 'a', 'a', 'a', 'an', 'final' (top activation 1.13); on
everyday text 'soft', 'short', 'ricular', 'tiny', 'simple' (top 2.17). Small corpora (about 8,300 tokens each): the numbers show the size
of the effect, not a precise rate.
