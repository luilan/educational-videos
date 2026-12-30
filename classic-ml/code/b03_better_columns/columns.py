"""python columns.py [--test]: the same linear regression as in episode 2, with better columns. Writes results.json with --test.

The columns are chosen on a trial period: we learn from the past without its last eight weeks, and try the columns on those eight weeks.
Only with --test we learn from the whole past, and look at the test weeks of the scoreboard.
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[1]))
from data import TEST, bikes, split

past, test = split(bikes())
TRIAL = TEST - timedelta(days=56)
WEEKS8 = timedelta(days=56)


def temp(r):
    return r["temp"] * 47 - 8


def raw(r):
    """The columns of episode 2: every one is a plain number."""
    return [1.0, temp(r), r["humidity"] * 100, r["wind"] * 67, r["weather"], r["workday"], r["hour"], r["month"], (r["day"] - date(2011, 1, 1)).days]


def one_of(value, values):
    """One column for each possible value: 1 for the right one, 0 for all others."""
    return [float(value == v) for v in values]


def weather(r):
    return [temp(r), temp(r) ** 2, r["humidity"] * 100, r["wind"] * 67] + one_of(min(r["weather"], 3), (2, 3))


def hours(r):
    return weather(r) + [(r["day"] - date(2011, 1, 1)).days, r["workday"]] + one_of(r["hour"], range(24))


def hours_by_day(r):
    """48 columns: every hour of a workday, and every hour of a free day."""
    return weather(r) + [(r["day"] - date(2011, 1, 1)).days] + one_of((r["hour"], r["workday"]), [(h, w) for w in (0, 1) for h in range(24)])


HOURS = [(h, w) for w in (0, 1) for h in range(24)]


def grow(r):
    """Growth for each hour: the 48 columns again, multiplied by the date. So the rush hour can grow faster than the night."""
    o = one_of((r["hour"], r["workday"]), HOURS)
    d = (r["day"] - date(2011, 1, 1)).days / 600
    return weather(r) + o + [d * v for v in o]


def part_of_day(h):
    return [float(a <= h < b) for a, b in ((0, 6), (6, 10), (10, 16), (16, 20), (20, 24))]


def weather_by_time(r):
    """Weather for each part of the day: rain at three at night changes nothing, rain at five in the afternoon does."""
    return grow(r)[6:] + [p * v for p in part_of_day(r["hour"]) for v in weather(r)]


def solve(rows, columns, ridge=1e-3):
    """Least squares. The tiny number on the diagonal keeps it solvable when a column is always 0 or two columns say the same."""
    X, y = np.array([columns(r) for r in rows], float), np.array([r["bikes"] for r in rows], float)
    s = np.abs(X).max(0) + 1e-9
    Z = X / s
    return np.linalg.solve(Z.T @ Z + ridge * np.eye(Z.shape[1]), Z.T @ y) / s


def guess(rows, columns, w):
    return np.maximum(np.array([columns(r) for r in rows], float) @ w, 0)          # nobody rents fewer than 0 bikes


def simple(rows, new):
    """The number to beat, from episode 1: the average for the hour and the kind of day."""
    g = {}
    for r in rows:
        g.setdefault((r["hour"], r["workday"]), []).append(r["bikes"])
    return np.array([np.mean(g[r["hour"], r["workday"]]) for r in new])


def last(rows, end, weeks=8):
    return [r for r in rows if end - timedelta(days=7 * weeks) <= r["day"] < end]


STEPS = {"raw columns": (raw, None), "each hour its own column": (hours, None), "hours of workdays and free days": (hours_by_day, None), "growth for each hour": (grow, None),
         "weather for each part of the day": (weather_by_time, None), "side test: hours of workdays and free days, last 8 weeks": (hours_by_day, 8),
         "side test: everything, last 8 weeks": (weather_by_time, 8)}


def run(learn, new, end):
    y = np.array([r["bikes"] for r in new], float)
    out, W = {"simple guess": simple(last(learn, end), new)}, {}
    for n, (c, weeks) in STEPS.items():
        W[n] = solve(last(learn, end, weeks) if weeks else learn, c)
        out[n] = guess(new, c, W[n])
    return y, out, W


def draws(rows, n=2000):
    """Whole days, drawn again and again (episode 1)."""
    days = sorted({r["day"] for r in rows})
    of_day = [np.array([i for i, r in enumerate(rows) if r["day"] == d]) for d in days]
    rng = np.random.default_rng(0)
    return [np.concatenate([of_day[i] for i in rng.integers(0, len(days), len(days))]) for _ in range(n)]


if __name__ == "__main__":
    new = [r for r in past if r["day"] >= TRIAL]
    y, g, _ = run([r for r in past if r["day"] < TRIAL], new, TRIAL)
    out = {"trial": {k: float(np.abs(v - y).mean()) for k, v in g.items()}}
    for k, v in out["trial"].items():
        print(f"trial  {k:58} {v:6.1f}")
    if "--test" in sys.argv:
        y, g, W = run(past, test, TEST)
        D = draws(test)
        out["test"] = {}
        for k, v in g.items():
            e = np.abs(v - y)
            lo, hi = np.percentile([e[d].mean() for d in D], [2.5, 97.5])
            diff = np.abs(g["simple guess"] - y) - e
            dlo, dhi = np.percentile([diff[d].mean() for d in D], [2.5, 97.5])
            out["test"][k] = {"error": e.mean(), "low": lo, "high": hi, "too low by": (y - v).mean(), "columns": len(STEPS[k][0](test[0])) if k in STEPS else None,
                              "better than the simple guess by": [diff.mean(), dlo, dhi], "by hour": [float(np.mean([a for a, r in zip(v, test) if r["hour"] == h and r["workday"] == 1])) for h in range(24)],
                              "storm": [float(a) for a, r in zip(v, test) if str(r["day"]) == "2012-10-30"]}
            print(f"test   {k:58} {e.mean():6.1f} [{lo:.1f}, {hi:.1f}]  better than the simple guess by {diff.mean():6.1f} [{dlo:.1f}, {dhi:.1f}]  too low by {(y - v).mean():6.1f}")
        out["truth by hour"] = [float(np.mean([a for a, r in zip(y, test) if r["hour"] == h and r["workday"] == 1])) for h in range(24)]
        out["truth by hour, free days"] = [float(np.mean([a for a, r in zip(y, test) if r["hour"] == h and r["workday"] == 0])) for h in range(24)]
        out["storm truth"] = [r["bikes"] for r in test if str(r["day"]) == "2012-10-30"]
        out["storm hours"] = [r["hour"] for r in test if str(r["day"]) == "2012-10-30"]
        # what rain does, from the weights: light rain (3) against clear, for each part of the day; growth of single hours in 100 days
        w = W["weather for each part of the day"]
        out["rain"] = dict(zip(("night", "morning", "midday", "afternoon", "evening"), [float(w[96 + 6 * i + 5]) for i in range(5)]))
        out["growth in 100 days, workday"] = {h: float(w[48 + 24 + h]) / 6 for h in (3, 8, 12, 17)}
        print(out["rain"], out["growth in 100 days, workday"], out["storm truth"], [round(v) for v in out["test"]["weather for each part of the day"]["storm"]])
        for wet in (0, 1):
            ix = [i for i, r in enumerate(test) if (r["weather"] >= 3) == wet]
            print("rain" if wet else "dry", len(ix), {k: round(float(np.abs(g[k] - y)[ix].mean()), 1) for k in ("simple guess", "weather for each part of the day")})
            out["rain hours" if wet else "dry hours"] = {"n": len(ix), **{k: float(np.abs(g[k] - y)[ix].mean()) for k in ("simple guess", "weather for each part of the day")}}
        Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
