# Math for Machine Learning, Properly · episode 6 · Derivatives as Linear Maps

The derivative of a function from n numbers to m numbers is an m×n matrix, the Jacobian. `jac.py` computes one by
hand, checks a tanh layer's Jacobian three ways, verifies the chain rule as a matrix product, and times reverse mode
(backpropagation) against forward mode on a 1000-input MLP and on GPT-2 small.

```bash
pip install -r requirements.txt
python jac.py            # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, 8 CPU threads, also in `run_2026-12-11.txt`; timings vary by machine):

- f(x, y) = (x²y, x + 3y) at (1, 2): J = [[4, 1], [1, 3]]; step (0.1, −0.05): J·step = (0.35, −0.05), true change
  (0.3595, −0.05).
- tanh layer (4×3): finite differences differ from diag(1 − y²)·W by 8e-11, autograd by 3e-17.
- Chain rule: J₂ (2×4) · J₁ (4×3) equals the composition's Jacobian to 2e-16.
- 1000-input MLP: reverse mode 0.52 ms (one pass), forward mode 1,187 ms (1000 passes): 2,287× slower.
- GPT-2 small (124,439,808 parameters, 256 tokens): forward 0.178 s, forward + backward 0.585 s (3.3×). Forward mode
  would need one pass per parameter, about 256 days.
