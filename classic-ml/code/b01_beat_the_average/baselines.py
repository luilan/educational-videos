"""python baselines.py: how good are guesses without any learning method? Writes results.json.

Bikes, hour by hour. Every guess may use only what was known before: the past (until 10 September 2012), or for "last week" the same hour seven days earlier.
The error is the average distance between guess and truth, in bikes. Error bars: 2,000 times, we draw the test days again (whole days, because the hours of
one day are alike).
"""
import json
import sys
from collections import defaultdict
from datetime import timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import SEALED, TEST, bikes, split

past, test = split(bikes())
y = np.array([r["bikes"] for r in test])
known = {(r["day"], r["hour"]): r["bikes"] for r in past + test}


def average_by(*columns, rows=past):
    """The average of all past hours that have the same values in these columns."""
    g = defaultdict(list)
    for r in rows:
        g[tuple(r[c] for c in columns)].append(r["bikes"])
    mean = {k: np.mean(v) for k, v in g.items()}
    return np.array([mean[tuple(r[c] for c in columns)] for r in test])


def last_week():
    """The same hour, seven days earlier (if that hour is missing, 14, 21, ... days)."""
    return np.array([next(known[r["day"] - timedelta(days=7 * w), r["hour"]] for w in range(1, 9) if (r["day"] - timedelta(days=7 * w), r["hour"]) in known) for r in test])


recent = [r for r in past if r["day"] >= TEST - timedelta(days=56)]
G = {"the average": average_by(), "average for the hour": average_by("hour"), "hour and kind of day": average_by("hour", "workday"),
     "hour and kind of day, last 8 weeks only": average_by("hour", "workday", rows=recent), "same hour last week": last_week()}
days = sorted({r["day"] for r in test})
of_day = [np.array([i for i, r in enumerate(test) if r["day"] == d]) for d in days]
rng = np.random.default_rng(0)
draws = [np.concatenate([of_day[i] for i in rng.integers(0, len(days), len(days))]) for _ in range(2000)]
out = {"past hours": len(past), "test hours": len(test), "test from": str(TEST), "test until": str(SEALED - timedelta(days=1)), "test mean": y.mean(), "past mean": np.mean([r["bikes"] for r in past]),
       "guesses": {}}
base = np.abs(G["the average"] - y)
print({k: v for k, v in out.items() if k != "guesses"})
for name, g in G.items():
    e = np.abs(g - y)
    lo, hi = np.percentile([e[d].mean() for d in draws], [2.5, 97.5])
    out["guesses"][name] = {"error": e.mean(), "low": lo, "high": hi, "too low by": (y - g).mean()}
    print(f"{name:42} error {e.mean():6.1f}  [{lo:.1f}, {hi:.1f}]   on average too low by {(y - g).mean():6.1f}")
a, b = (np.abs(G[k] - y) for k in ("hour and kind of day, last 8 weeks only", "same hour last week"))
diff = [(b[d] - a[d]).mean() for d in draws]
out["last week minus last 8 weeks"] = [float((b - a).mean()), *map(float, np.percentile(diff, [2.5, 97.5]))]
print("last week minus last 8 weeks:", out["last week minus last 8 weeks"])
out["by hour"] = {k: [float(np.mean([v for v, r in zip(vals, test) if r["hour"] == h and r["workday"] == 1])) for h in range(24)] for k, vals in {"truth": y, **G}.items()}
out["example week"] = [{"day": str(r["day"]), "hour": r["hour"], "bikes": r["bikes"], **{k: float(G[k][i]) for k in G}} for i, r in enumerate(test) if 20 <= (r["day"] - TEST).days < 27]
quarter = defaultdict(list)
for r in past:
    quarter[f"{r['day'].year} Q{(r['day'].month + 2) // 3}"].append(r["bikes"])
out["bikes per hour by quarter"] = {k: float(np.mean(v)) for k, v in quarter.items()}
out["storm"] = [{"hour": r["hour"], "bikes": r["bikes"], "weather": r["weather"], "guess": float(G["hour and kind of day, last 8 weeks only"][i])} for i, r in enumerate(test) if str(r["day"]) == "2012-10-30"]
print(out["bikes per hour by quarter"], out["storm"])
worst = sorted(((float(np.abs(G["same hour last week"] - y)[ix].mean()), str(d), int(y[ix].sum())) for d, ix in zip(days, of_day)), reverse=True)[:6]
out["worst days for last week"] = worst
print(worst)
Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
