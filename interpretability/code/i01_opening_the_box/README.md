# Interpretability, Hands-On, episode 1 · Opening the Box

The model read throughout the series' tiny-model episodes: **the adder**, tiny_gpt (2 layers, 64 dimensions, 4 heads
per layer, 102,413 parameters, one token per character) trained with full supervision to add two-digit numbers
("47+38=" → "85."). `adder.py` defines it with explicit attention so that a forward pass can record everything: the
residual stream before and after each layer, every head's attention weights, every MLP neuron.

```bash
pip install -r requirements.txt
python adder.py      # ~5 min on a CPU → adder.pt (committed)
python opening.py    # seconds → opening.json
```

Results (2026-12-02):

- **Accuracy**: 1,000 of 1,000 held-out sums right (6,000 training steps; 7,100 training sums).
- **One forward pass** over "47+38=85." records 9,288 numbers: residual stream (3 points × 9 positions × 64), attention
  weights (2 layers × 4 heads × 9 × 9), MLP neurons (2 layers × 9 × 256), attention and MLP outputs. Active neurons
  (> 0.1): 620 of 2,304 in layer 1, 854 of 2,304 in layer 2.
- **Readout** (final layer norm + unembedding applied to each stage; 920 test sums with two-digit answers):
  probability of the right first digit 5.8% before layer 1, 11.4% after layer 1, 99.9% after layer 2 (second digit
  7.7%, 14.8%, 99.8%).
- **Attention** of layer 1 while writing the first digit (average over the same sums): heads 2 and 3 put 0.38-0.47 on
  each tens digit, heads 1 and 4 put 0.31-0.46 on each units digit.
