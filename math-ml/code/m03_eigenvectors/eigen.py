"""Eigenvectors: the directions a matrix only stretches, and what repeated multiplication does.

    pip install -r requirements.txt
    python eigen.py            # writes results.json

1. By hand: A = [[2, 1], [1, 2]] has eigenvectors (1, 1) (eigenvalue 3) and (1, -1) (eigenvalue 1).
   Power iteration from (1, 0): multiply, normalise, repeat; the error shrinks by 1/3 per step.
2. Repeated multiplication: 50 random 768x768 layers with entries of scale s/sqrt(768) (largest eigenvalue size ~ s).
   s = 0.9 fades, 1.0 holds roughly steady, 1.1 explodes.
3. Rotation: [[cos t, -sin t], [sin t, cos t]] has complex eigenvalues e^{+-it}, size 1: lengths never change.
   RoPE (rotary position embeddings) rotates each pair of query/key numbers by position x frequency. From
   Qwen2.5-0.5B's config (head size 64, rope_theta 1e6): the 32 frequencies, and a check that the attention score
   depends only on the distance between positions.
4. Power iteration on a real matrix: the covariance of GPT-2 small's token embeddings (768x768). Steps to converge vs
   numpy's eigh, and the ratio of the top two eigenvalues that sets the speed.
"""
import json

import numpy as np
import torch
from transformers import AutoConfig, GPT2Model

res = {}
rng = np.random.default_rng(0)

# 1. by hand
A = np.array([[2.0, 1.0], [1.0, 2.0]])
w, V = np.linalg.eigh(A)
res["hand"] = {"A": A.tolist(), "eigenvalues": w.tolist(), "A_11": (A @ [1, 1]).tolist(), "A_1m1": (A @ [1, -1]).tolist(),
               "A_10": (A @ [1, 0]).tolist()}
print("eigenvalues", w, " A(1,1) =", A @ [1, 1], " A(1,-1) =", A @ [1, -1], " A(1,0) =", A @ [1, 0])
v = np.array([1.0, 0.0])
target = np.array([1.0, 1.0]) / np.sqrt(2)
steps = []
for k in range(8):
    ang = np.degrees(np.arccos(np.clip(abs(v @ target) / np.linalg.norm(v), -1, 1)))
    steps.append({"k": k, "v": (v / np.linalg.norm(v)).round(4).tolist(), "angle_deg": round(float(ang), 3)})
    v = A @ v
    v = v / np.linalg.norm(v)
res["power_hand"] = steps
for s in steps:
    print(f"step {s['k']}: v = {s['v']}  angle to (1,1): {s['angle_deg']:.3f}°")

# 2. repeated multiplication through 50 random layers
n, L = 768, 50
x0 = rng.standard_normal(n)
x0 /= np.linalg.norm(x0)
layers = [rng.standard_normal((n, n)) / np.sqrt(n) for _ in range(L)]
res["deep"] = {}
for s in (0.9, 1.0, 1.1):
    x, norms = x0.copy(), [1.0]
    for Wl in layers:
        x = s * (Wl @ x)
        norms.append(float(np.linalg.norm(x)))
    res["deep"][str(s)] = norms
    print(f"scale {s}: length after 10/25/50 layers {norms[10]:.3g} / {norms[25]:.3g} / {norms[50]:.3g}  (s^50 = {s**50:.3g})")
rho = float(np.abs(np.linalg.eigvals(layers[0])).max())
res["spectral_radius_one_layer"] = rho
print(f"largest |eigenvalue| of one layer (s = 1): {rho:.3f}")

# 3. rotation and RoPE
t = np.radians(30)
Rm = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
ev = np.linalg.eigvals(Rm)
res["rotation"] = {"deg": 30, "eigenvalues": [[float(e.real), float(e.imag)] for e in ev], "abs": [float(abs(e)) for e in ev]}
print("rotation 30°: eigenvalues", ev.round(4), " sizes", np.abs(ev).round(6))
cfg = AutoConfig.from_pretrained("Qwen/Qwen2.5-0.5B")
d = cfg.hidden_size // cfg.num_attention_heads
freqs = cfg.rope_theta ** (-np.arange(0, d, 2) / d)          # radians per token, one per pair
res["rope"] = {"head_dim": d, "theta": cfg.rope_theta, "pairs": d // 2, "fastest_rad_per_token": float(freqs[0]),
               "slowest_rad_per_token": float(freqs[-1]), "fastest_period_tokens": float(2 * np.pi / freqs[0]),
               "slowest_period_tokens": float(2 * np.pi / freqs[-1]),
               "periods": [float(2 * np.pi / f) for f in freqs]}
print(f"RoPE: head size {d}, {d // 2} pairs; periods from {2 * np.pi / freqs[0]:.2f} to {2 * np.pi / freqs[-1]:.3g} tokens")


def rope(vec, pos):
    out = vec.copy()
    a, b = vec[0::2], vec[1::2]
    c, s_ = np.cos(pos * freqs), np.sin(pos * freqs)
    out[0::2], out[1::2] = a * c - b * s_, a * s_ + b * c
    return out


q, k = rng.standard_normal(d), rng.standard_normal(d)
pairs = [(5, 2), (103, 100), (1003, 1000)]
scores = [float(rope(q, m) @ rope(k, nn)) for m, nn in pairs]
res["rope"]["score_check"] = {"pairs": pairs, "scores": scores, "norm_before": float(np.linalg.norm(q)),
                              "norm_after_pos_1000": float(np.linalg.norm(rope(q, 1000)))}
print("score for positions (5,2), (103,100), (1003,1000):", np.round(scores, 6),
      f" |q| {np.linalg.norm(q):.6f} -> {np.linalg.norm(rope(q, 1000)):.6f} after rotating to position 1000")

# 4. power iteration on GPT-2's embedding covariance
E = GPT2Model.from_pretrained("openai-community/gpt2").wte.weight.detach().numpy().astype(np.float64)
E = E - E.mean(0)
C = E.T @ E / len(E)
wC = np.linalg.eigh(C)[0][::-1]
v = rng.standard_normal(768)
hist = []
for k in range(1, 201):
    v = C @ v
    v /= np.linalg.norm(v)
    lam = float(v @ C @ v)
    hist.append(lam)
conv = next(k for k, l in enumerate(hist, 1) if abs(l - wC[0]) / wC[0] < 1e-6)
res["gpt2_cov"] = {"top": float(wC[0]), "second": float(wC[1]), "ratio": float(wC[1] / wC[0]), "estimates": hist[:60],
                   "steps_to_1e-6": conv}
print(f"GPT-2 embedding covariance: top eigenvalue {wC[0]:.5f}, second {wC[1]:.5f}, ratio {wC[1] / wC[0]:.3f}; "
      f"power iteration within 1e-6 after {conv} steps; estimates at 1/5/20: {hist[0]:.5f} {hist[4]:.5f} {hist[19]:.5f}")

json.dump(res, open("results.json", "w"), indent=1)
