"""Scaling on a budget: fit a scaling law to our 9 runs and choose the model for a one-day run.

    python fit.py            # reads run_d<width>_s<steps>.json; writes fit.json

Each run: N = all parameters, D = training tokens, C = 6 N D, L = final test loss, and its wall-clock seconds.
1. Equal compute: runs of about the same C compared directly.
2. Fit L(N, D) = E + A / N^alpha + B / D^beta (the form of Hoffmann et al. 2022, "Chinchilla") by least squares on
   log-parameters, to all 9 points.
3. Speed: tokens per second as a function of N, fitted as a power law to our 9 runs.
4. For a 24-hour budget: for each model size, the tokens it can read in a day and the predicted loss; the best size.
   This extrapolates far beyond the data (16M tokens -> hundreds of millions), so treat it as a guide.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

runs = []
for f in sorted(Path(".").glob("run_d*_s*.json")):
    r = json.load(open(f))
    c = r["curve"][-1]
    runs.append({"name": f.stem[4:], "N": r["params"], "D": c["tokens"], "L": c["valid_loss"], "seconds": r["seconds"],
                 "d": r["config"]["d"]})
for r in runs:
    r["C"] = 6 * r["N"] * r["D"]
    r["tok_s"] = r["D"] / r["seconds"]
N = np.array([r["N"] for r in runs], float); D = np.array([r["D"] for r in runs], float); L = np.array([r["L"] for r in runs])


def model(p, N, D):
    E, a, b, al, be = p
    return E + math.e ** a / N ** al + math.e ** b / D ** be


res = least_squares(lambda p: model(p, N, D) - L, x0=[1.5, 5.0, 8.0, 0.35, 0.35],
                    bounds=([0, -5, -5, 0.05, 0.05], [4, 30, 30, 1.5, 1.5]))
E, a, b, al, be = res.x
pred = model(res.x, N, D)
# speed: tokens/s = k * N^-g
g, logk = np.polyfit(np.log(N), np.log([r["tok_s"] for r in runs]), 1)
speed = lambda n: math.exp(logk) * n ** g
day = []
for n in np.geomspace(2e6, 60e6, 30):
    dd = speed(n) * 86400
    day.append({"N": n, "tokens": dd, "tokens_per_param": dd / n, "pred_loss": float(model(res.x, n, dd))})
best = min(day, key=lambda x: x["pred_loss"])
out = {"runs": runs, "fit": {"E": E, "A": math.e ** a, "B": math.e ** b, "alpha": al, "beta": be,
                             "rms_error": float(np.sqrt(np.mean((pred - L) ** 2)))},
       "speed": {"k": math.exp(logk), "exponent": g}, "one_day": day, "best_one_day": best}
json.dump(out, open("fit.json", "w"), indent=1)
for r, p in zip(runs, pred):
    print(f"{r['name']:12s} N {r['N'] / 1e6:5.1f}M  D {r['D'] / 1e6:5.1f}M  C {r['C']:.2e}  loss {r['L']:.3f} (fit {p:.3f})  {r['tok_s']:,.0f} tokens/s")
print(f"fit: L = {E:.3f} + {math.e ** a:.3g}/N^{al:.3f} + {math.e ** b:.3g}/D^{be:.3f}; rms error {out['fit']['rms_error']:.4f}")
print(f"speed: tokens/s = {math.exp(logk):.3g} x N^{g:.3f}")
for x in day[::3]:
    print(f"  one day at {x['N'] / 1e6:5.1f}M params: {x['tokens'] / 1e6:6.0f}M tokens ({x['tokens_per_param']:5.0f}/param), predicted loss {x['pred_loss']:.3f}")
print(f"best for one day: {best['N'] / 1e6:.1f}M parameters, {best['tokens'] / 1e6:.0f}M tokens ({best['tokens_per_param']:.0f} per parameter), predicted loss {best['pred_loss']:.3f}")
