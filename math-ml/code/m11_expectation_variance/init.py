"""Expectation and variance: why weights are initialised with scale 1/sqrt(n).

    pip install -r requirements.txt
    python init.py           # writes results.json (seconds on a CPU)

1. By hand: one die has mean 3.5 and variance 35/12; for the sum of 10 dice means add (35) and, because the dice are
   independent, variances add (29.2). Checked by simulation.
2. A neuron's input w . x with n = 768 inputs, w and x independent with mean 0 and variance 1: variance n, standard
   deviation sqrt(768) = 27.7. Scaling w by 1/sqrt(n) brings it back to 1.
3. 20 random layers of width 768: activation size (RMS) layer by layer for linear layers with weight std s/sqrt(n),
   s = 0.8, 1, 1.25; ReLU layers with std 1/sqrt(n) and sqrt(2)/sqrt(n) (He); tanh with 1/sqrt(n).
4. PyTorch's default nn.Linear initialisation (uniform in +-1/sqrt(n), std 1/sqrt(3n)) through 20 ReLU layers.
"""
import json

import numpy as np
import torch

rng = np.random.default_rng(0)
res = {}

# 1. dice
faces = np.arange(1, 7)
mean, var = faces.mean(), faces.var()
rolls = rng.integers(1, 7, size=(200000, 10))
s10 = rolls.sum(1)
res["dice"] = {"mean": mean, "var": var, "sum10_mean": 10 * mean, "sum10_var": 10 * var,
               "sim_sum10_mean": float(s10.mean()), "sim_sum10_var": float(s10.var()),
               "avg10_var": var / 10, "sim_avg10_var": float(rolls.mean(1).var())}
print(f"one die: mean {mean}, variance {var:.4f}; sum of 10: mean {10 * mean}, variance {10 * var:.3f} "
      f"(simulated {s10.mean():.3f}, {s10.var():.3f}); average of 10: variance {var / 10:.4f} (simulated {rolls.mean(1).var():.4f})")

# 2. one neuron
n = 768
W = rng.standard_normal((20000, n)); X = rng.standard_normal((20000, n))
dots = (W * X).sum(1)
dots_s = dots / np.sqrt(n)
res["neuron"] = {"n": n, "std": float(dots.std()), "theory": float(np.sqrt(n)), "std_scaled": float(dots_s.std())}
print(f"w.x with n = {n}: std {dots.std():.2f} (theory {np.sqrt(n):.2f}); with w scaled by 1/sqrt(n): {dots_s.std():.3f}")

# 3. deep stacks
L = 20
x0 = rng.standard_normal((512, n))


def rms(a):
    return float(np.sqrt((a ** 2).mean()))


def stack(act, s, layers=L, seed=1):
    r = np.random.default_rng(seed)
    x = x0.copy()
    out = [rms(x)]
    for _ in range(layers):
        Wl = r.standard_normal((n, n)) * s / np.sqrt(n)
        x = act(x @ Wl)
        out.append(rms(x))
    return out


lin = lambda z: z
relu = lambda z: np.maximum(z, 0)
cases = {"linear s=0.8": (lin, 0.8), "linear s=1": (lin, 1.0), "linear s=1.25": (lin, 1.25),
         "relu s=1": (relu, 1.0), "relu s=sqrt2 (He)": (relu, np.sqrt(2)), "tanh s=1": (np.tanh, 1.0)}
res["stacks"] = {}
for name, (act, s) in cases.items():
    tr = stack(act, s)
    res["stacks"][name] = tr
    print(f"{name:20s}: RMS after 5/10/20 layers {tr[5]:.3g} / {tr[10]:.3g} / {tr[20]:.3g}")
res["theory"] = {"linear_0.8_20": 0.8 ** 20, "linear_1.25_20": 1.25 ** 20, "relu_1_20": 0.5 ** 10}

# 4. PyTorch default init
torch.manual_seed(0)
x = torch.tensor(x0, dtype=torch.float32)
tr = [float(x.pow(2).mean().sqrt())]
with torch.no_grad():
    for _ in range(L):
        lin_ = torch.nn.Linear(n, n)
        x = torch.relu(lin_(x))
        tr.append(float(x.pow(2).mean().sqrt()))
torch.manual_seed(0)
x = torch.tensor(x0, dtype=torch.float32)
tr_nb = [float(x.pow(2).mean().sqrt())]
with torch.no_grad():
    for _ in range(L):
        lin_ = torch.nn.Linear(n, n)
        lin_.bias.zero_()                       # same weights as above, biases removed
        x = torch.relu(lin_(x))
        tr_nb.append(float(x.pow(2).mean().sqrt()))
w_std = float(torch.nn.Linear(n, n).weight.detach().std())
res["torch_default"] = {"rms": tr, "rms_no_bias": tr_nb, "weight_std": w_std, "one_over_sqrt_3n": float(1 / np.sqrt(3 * n)),
                        "he_std": float(np.sqrt(2 / n))}
print(f"torch default Linear: weight std {w_std:.5f} (1/sqrt(3n) = {1 / np.sqrt(3 * n):.5f}; He would be {np.sqrt(2 / n):.5f}); "
      f"ReLU stack RMS after 5/10/20 layers {tr[5]:.3g} / {tr[10]:.3g} / {tr[20]:.3g}; without biases {tr_nb[5]:.3g} / {tr_nb[10]:.3g} / {tr_nb[20]:.3g}")
json.dump(res, open("results.json", "w"), indent=1)
