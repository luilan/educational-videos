"""Derivatives as linear maps: the Jacobian, the chain rule as a matrix product, forward vs reverse mode.

    pip install -r requirements.txt
    python jac.py            # writes results.json (about a minute on a CPU)

1. By hand: f(x, y) = (x^2 y, x + 3y) at (1, 2). Jacobian [[2xy, x^2], [1, 3]] = [[4, 1], [1, 3]]; the linear map
   predicts how a small step moves the output.
2. A layer y = tanh(Wx + b) (4 outputs, 3 inputs): Jacobian diag(1 - y^2) W, by formula, finite differences and autograd.
3. Chain rule: two layers; the Jacobian of the composition = J2 @ J1.
4. Forward vs reverse mode: an MLP 1000 -> 1000 -> 1000 -> 1. Full gradient with one reverse pass (vjp) vs 1000
   forward-mode passes (jvp). And GPT-2 small: forward time vs forward + backward time for the gradient of the loss
   with respect to all 124M parameters.
"""
import json
import time

import numpy as np
import torch
from torch.func import jacfwd, jacrev, jvp, vjp
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
torch.manual_seed(0)
res = {}

# 1. by hand
f = lambda v: torch.stack([v[0] ** 2 * v[1], v[0] + 3 * v[1]])
p = torch.tensor([1.0, 2.0], dtype=torch.float64)
J = torch.autograd.functional.jacobian(f, p)
step = torch.tensor([0.1, -0.05], dtype=torch.float64)
exact = f(p + step) - f(p)
lin = J @ step
res["hand"] = {"point": p.tolist(), "f": f(p).tolist(), "J": J.tolist(), "step": step.tolist(), "exact_change": exact.tolist(),
               "linear_change": lin.tolist()}
print(f"f(1,2) = {f(p).tolist()}  J = {J.tolist()}  step {step.tolist()}: exact change {exact.numpy().round(5)}, J·step {lin.numpy().round(5)}")

# 2. one layer
W = torch.randn(4, 3, dtype=torch.float64)
b = torch.randn(4, dtype=torch.float64)
x = torch.randn(3, dtype=torch.float64)
layer = lambda v: torch.tanh(W @ v + b)
y = layer(x)
J_formula = torch.diag(1 - y ** 2) @ W
eps = 1e-6
J_fd = torch.stack([(layer(x + eps * e) - layer(x - eps * e)) / (2 * eps) for e in torch.eye(3, dtype=torch.float64)], dim=1)
J_auto = torch.autograd.functional.jacobian(layer, x)
res["layer"] = {"J_formula": J_formula.tolist(), "fd_vs_formula": float((J_fd - J_formula).abs().max()),
                "auto_vs_formula": float((J_auto - J_formula).abs().max())}
print(f"layer Jacobian 4x3: finite differences differ by {res['layer']['fd_vs_formula']:.1e}, autograd by {res['layer']['auto_vs_formula']:.1e}")

# 3. chain rule
W2 = torch.randn(2, 4, dtype=torch.float64)
layer2 = lambda u: torch.tanh(W2 @ u)
J1 = torch.autograd.functional.jacobian(layer, x)
J2 = torch.autograd.functional.jacobian(layer2, layer(x))
Jc = torch.autograd.functional.jacobian(lambda v: layer2(layer(v)), x)
res["chain"] = {"J1_shape": list(J1.shape), "J2_shape": list(J2.shape), "Jc": Jc.tolist(),
                "product_vs_auto": float((J2 @ J1 - Jc).abs().max())}
print(f"chain: J2 (2x4) @ J1 (4x3) vs Jacobian of the composition: max difference {res['chain']['product_vs_auto']:.1e}")

# 4a. forward vs reverse on an MLP with 1000 inputs and one output
n = 1000
Ws = [torch.randn(n, n) / np.sqrt(n) for _ in range(2)] + [torch.randn(1, n) / np.sqrt(n)]
net = lambda v: (Ws[2] @ torch.tanh(Ws[1] @ torch.tanh(Ws[0] @ v)))[0]
v0 = torch.randn(n)
t0 = time.perf_counter()
for _ in range(20):
    out, back = vjp(net, v0)
    g_rev = back(torch.tensor(1.0))[0]
t_rev = (time.perf_counter() - t0) / 20
t0 = time.perf_counter()
g_fwd = torch.stack([jvp(net, (v0,), (e,))[1] for e in torch.eye(n)])
t_fwd = time.perf_counter() - t0
t0 = time.perf_counter()
for _ in range(20):
    net(v0)
t_f = (time.perf_counter() - t0) / 20
res["modes"] = {"inputs": n, "reverse_s": t_rev, "forward_mode_s": t_fwd, "plain_forward_s": t_f,
                "max_diff": float((g_rev - g_fwd).abs().max()), "ratio": t_fwd / t_rev}
print(f"gradient of a 1000-input MLP: reverse mode {t_rev * 1e3:.2f} ms (one pass), forward mode {t_fwd * 1e3:.0f} ms "
      f"(1000 passes), ratio {t_fwd / t_rev:.0f}x; plain forward {t_f * 1e3:.2f} ms; gradients agree to {res['modes']['max_diff']:.1e}")

# 4b. GPT-2: one backward pass gives all 124M partial derivatives
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
model = GPT2LMHeadModel.from_pretrained("openai-community/gpt2")
ids = tok(open("eval_text.txt").read(), return_tensors="pt").input_ids[:, :256]
nparam = sum(q.numel() for q in model.parameters())
for _ in range(2):                                                   # warm-up
    model(ids, labels=ids).loss.backward()
model.zero_grad()
tf, tb = [], []
for _ in range(5):
    t0 = time.perf_counter()
    with torch.no_grad():
        model(ids, labels=ids)
    tf.append(time.perf_counter() - t0)
    t0 = time.perf_counter()
    model(ids, labels=ids).loss.backward()
    tb.append(time.perf_counter() - t0)
    model.zero_grad()
fwd, both = float(np.median(tf)), float(np.median(tb))
res["gpt2"] = {"params": nparam, "tokens": int(ids.shape[1]), "forward_s": fwd, "forward_backward_s": both,
               "ratio": both / fwd, "forward_mode_estimate_days": nparam * fwd / 86400}
print(f"GPT-2 ({nparam:,} parameters, 256 tokens): forward {fwd:.3f} s, forward+backward {both:.3f} s ({both / fwd:.1f}x); "
      f"forward mode would need {nparam:,} passes = {nparam * fwd / 86400:,.0f} days")
json.dump(res, open("results.json", "w"), indent=1)
