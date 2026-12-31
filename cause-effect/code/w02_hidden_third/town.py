"""python town.py: ice cream and swimmers in a made-up town. Warm days move both. Writes results.json.

We wrote the town, so we know the truth: how many swimmers one more ice cream brings (TRUE, 0 in the first town).
A summer has 120 days. Every result is the middle of 2,000 summers, with the range of the middle 95%.
"slope" = extra swimmers that come with 100 more ice creams, from a straight line (least squares).
"""
import json
from pathlib import Path

import numpy as np

DAYS, SUMMERS = 120, 2000


def summer(g, true=0.0, holiday=0.0, more_ice=0.0):
    """One summer: temperature, school holiday (0 or 1), ice creams sold, swimmers. `more_ice`: we give away that many extra ice creams every day."""
    t = g.normal(24, 4, DAYS)
    h = (g.random(DAYS) < 0.5) * 1.0
    ice = 40 * t - 200 + 200 * holiday * h + g.normal(0, 100, DAYS) + more_ice
    swim = 30 * t - 300 + 200 * holiday * h + true * ice + g.normal(0, 80, DAYS)
    return t, h, ice, swim


def slope(ice, swim, *alike):
    """Swimmers for 100 more ice creams, with the columns `alike` held equal."""
    return 100 * np.linalg.lstsq(np.column_stack([ice, np.ones(len(ice)), *alike]), swim, rcond=None)[0][0]


def groups(t, width):
    """One column for each group of days, `width` degrees wide. Comparing happens only inside a group."""
    k = np.floor(t / width)
    return [(k == i) * 1.0 for i in np.unique(k)[1:]]


def inside(t, ice, swim, width):
    """Correlation inside the groups: every day minus the average of its group."""
    k = np.floor(t / width)
    a, b = ice.copy(), swim.copy()
    for i in np.unique(k):
        a[k == i] -= a[k == i].mean()
        b[k == i] -= b[k == i].mean()
    return np.corrcoef(a, b)[0, 1]


def many(f, seed, **kw):
    g = np.random.default_rng(seed)
    v = np.array([f(g, *summer(g, **kw)) for _ in range(SUMMERS)])
    lo, mid, hi = np.percentile(v, [2.5, 50, 97.5])
    return {"middle": float(mid), "low": float(lo), "high": float(hi)}


if __name__ == "__main__":
    out = {}
    corr = lambda g, t, h, i, s: np.corrcoef(i, s)[0, 1]
    out["correlation"] = {"all days": many(corr, 1)} | {f"groups of {w}": many(lambda g, t, h, i, s: inside(t, i, s, w), 1) for w in (1, 2, 4, 8)}
    ways = {"nothing": lambda g, t, h, i, s: slope(i, s),
            "groups of 8": lambda g, t, h, i, s: slope(i, s, *groups(t, 8)), "groups of 4": lambda g, t, h, i, s: slope(i, s, *groups(t, 4)),
            "groups of 2": lambda g, t, h, i, s: slope(i, s, *groups(t, 2)), "groups of 1": lambda g, t, h, i, s: slope(i, s, *groups(t, 1)),
            "temperature": lambda g, t, h, i, s: slope(i, s, t),
            "bad thermometer (2 degrees)": lambda g, t, h, i, s: slope(i, s, t + g.normal(0, 2, DAYS)), "bad thermometer (4 degrees)": lambda g, t, h, i, s: slope(i, s, t + g.normal(0, 4, DAYS)),
            "temperature and holiday": lambda g, t, h, i, s: slope(i, s, t, h)}
    for name, kw in (("no effect", {}), ("true effect 20", {"true": 0.2}), ("no effect, with holidays", {"holiday": 1.0})):
        out[name] = {k: many(f, 2, **kw) for k, f in ways.items()}
    # the summer in the video: the first of seed 24
    t, h, i, s = summer(np.random.default_rng(24))
    out["one"] = {"t": t.round(2).tolist(), "ice": i.round().tolist(), "swim": s.round().tolist(), "r": float(np.corrcoef(i, s)[0, 1]), "slope": float(slope(i, s)), "slope, temperature": float(slope(i, s, t)),
                  "band": [24, 26], "r band": float(np.corrcoef(i[(t >= 24) & (t < 26)], s[(t >= 24) & (t < 26)])[0, 1]), "days band": int(((t >= 24) & (t < 26)).sum()), "r inside 2": float(inside(t, i, s, 2)),
                  "r t ice": float(np.corrcoef(t, i)[0, 1]), "r t swim": float(np.corrcoef(t, s)[0, 1])}
    # the test that only a toy town allows: the same summer again (same weather, same chance), with 200 free ice creams a day
    for k, true in (("no effect", 0.0), ("true effect 20", 0.2)):
        a, b = (summer(np.random.default_rng(24), true=true, more_ice=m) for m in (0, 200))
        out[f"free ice, {k}"] = {"ice": [float(a[2].mean()), float(b[2].mean())], "swimmers": [float(a[3].mean()), float(b[3].mean())]}
    for k, v in out.items():
        print(k)
        for a, b in v.items():
            if not (isinstance(b, list) and len(b) > 5):
                print("   ", a, {x: round(y, 2) for x, y in b.items()} if isinstance(b, dict) else np.round(b, 3))
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
