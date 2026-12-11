# Math for Machine Learning, Properly · episode 11 · Expectation and Variance

Means add; for independent variables, variances add. `init.py` checks both with dice, applies them to a neuron with
768 inputs (spread √768 unless the weights are scaled by 1/√n), and pushes a signal through 20 random layers with
different initialisation scales, including PyTorch's default `nn.Linear`.

```bash
pip install -r requirements.txt
python init.py           # seconds on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- One die: mean 3.5, variance 2.917. Sum of 10: mean 35, variance 29.17 (simulated 35.01, 29.16). Average of 10:
  variance 0.292.
- w·x with 768 standard-normal terms: spread 27.66 (theory 27.71); weights × 1/√768: 0.998.
- 20 layers of width 768, signal size (RMS) after 20 layers: linear 0.8/√n → 0.0116, 1/√n → 1.00, 1.25/√n → 86.9;
  ReLU 1/√n → 0.00129; ReLU √2/√n (He) → 1.32; tanh 1/√n → 0.16.
- PyTorch default Linear: weight std 0.0208 = 1/√(3n) (He would be 0.0510). Through 20 ReLU layers the RMS settles at
  0.015 with the default biases; the same weights without biases leave 1.5e-8 of the input: the output is almost all
  bias.
