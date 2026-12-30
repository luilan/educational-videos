"""python leaks.py: three ways to a score that is too good to be true. Writes results.json.

1. A column that contains the answer (bikes: `registered`, the rentals by people with a subscription).
2. A random split (bikes): a method that copies the hours next to each other looks great, and fails on later weeks.
3. A column from the future (bank: the length of the call, to decide whom to call).
"""
import csv
import io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parents[1]), str(Path(__file__).parents[1] / "b03_better_columns")]
from columns import guess, simple, last, solve, weather_by_time
from data import HERE, TEST, bank, bikes, split

past, test = split(bikes())
mae = lambda g, rows: float(np.abs(np.asarray(g) - np.array([r["bikes"] for r in rows])).mean())
out = {}

# ---------------------------------------------------------------- 1. the answer in a column
sub = {}
for r in csv.DictReader(io.StringIO(zipfile.ZipFile(HERE / "bikes.zip").read("hour.csv").decode())):
    sub[r["dteday"], int(r["hr"])] = (int(r["registered"]), int(r["casual"]))
S = lambda r: sub[str(r["day"]), r["hour"]]
for name, f in {"honest": weather_by_time, "with registered": lambda r: weather_by_time(r) + [S(r)[0]], "with registered and casual": lambda r: weather_by_time(r) + list(S(r))}.items():
    out[name] = mae(guess(test, f, solve(past, f, 1e-9 if "casual" in name else 1e-3)), test)
    print(f"{name:32}{out[name]:8.2f}")
out["share registered"] = sum(S(r)[0] for r in test) / sum(r["bikes"] for r in test)


# ---------------------------------------------------------------- 2. the random split
def neighbours(known, new):
    """The average of the nearest known hour before and the nearest known hour after."""
    t = lambda r: r["day"].toordinal() * 24 + r["hour"]
    T = np.array([t(r) for r in known])
    o = np.argsort(T)
    T, Y = T[o], np.array([r["bikes"] for r in known], float)[o]
    g = []
    for r in new:
        i = np.searchsorted(T, t(r))
        near = [Y[j] for j in (i - 1, i) if 0 <= j < len(T)]
        g.append(np.mean(near))
    return np.array(g)


rows = past + test
mix = np.random.default_rng(0).permutation(len(rows))
rnd_test, rnd_past = [rows[i] for i in mix[:len(test)]], [rows[i] for i in mix[len(test):]]
for name, a, b in (("random split", rnd_past, rnd_test), ("later weeks", past, test)):
    out[name] = {"neighbour hours": mae(neighbours(a, b), b), "our line": mae(guess(b, weather_by_time, solve(a, weather_by_time)), b), "mean": float(np.mean([r["bikes"] for r in b]))}
    print(name, out[name])

# ---------------------------------------------------------------- 3. the call length
B = bank()
cut = int(len(B) * 0.8)
old, new = B[:cut], B[cut:]
JOBS, MONTHS, RES, EDU, CON = (sorted({r[k] for r in B}) for k in ("job", "month", "earlier result", "education", "contact"))


def customer(r):
    """What the bank knows before it calls."""
    one = lambda v, vs: [float(v == x) for x in vs]
    return [1.0, r["age"], np.log1p(max(r["balance"], 0)), r["balance"] < 0, r["housing"], r["loan"], r["default"], min(r["earlier calls"], 5), min(r["calls"], 10)] + \
        one(r["job"], JOBS) + one(r["earlier result"], RES) + one(r["education"], EDU) + one(r["contact"], CON) + one(r["marital"], ("single", "married", "divorced"))


def score(f, a, b):
    X, y = np.array([f(r) for r in a], float), np.array([r["yes"] for r in a], float)
    s = np.abs(X).max(0) + 1e-9
    w = np.linalg.solve((X / s).T @ (X / s) + 1e-3 * np.eye(X.shape[1]), (X / s).T @ y) / s
    return np.array([f(r) for r in b], float) @ w


y = np.array([r["yes"] for r in new])
n = len(new) // 10
out["bank"] = {"old": len(old), "new": len(new), "yes old": float(np.mean([r["yes"] for r in old])), "yes new": float(y.mean()), "first": n}
for name, f in {"by chance": None, "what the bank knows": customer, "with the call length": lambda r: customer(r) + [r["seconds"], np.log1p(r["seconds"])], "only the call length": lambda r: [1.0, r["seconds"]]}.items():
    s = np.random.default_rng(1).random(len(new)) if f is None else score(f, old, new)
    top = np.argsort(-s)[:n]
    out["bank"][name] = {"yes among the first": float(y.mean() * n) if f is None else int(y[top].sum())}
    print(f"{name:24} yes among the first {n}: {out['bank'][name]}")
sec = np.array([r["seconds"] for r in B])
yes = np.array([r["yes"] for r in B])
out["bank"]["by length"] = {k: [int(m.sum()), float(yes[m].mean())] for k, m in {"under 1 minute": sec < 60, "1 to 5 minutes": (sec >= 60) & (sec < 300), "5 to 10 minutes": (sec >= 300) & (sec < 600), "over 10 minutes": sec >= 600}.items()}
print({k: v for k, v in out["bank"].items() if not isinstance(v, dict)}, out["bank"]["by length"], out["share registered"])
Path(__file__).with_name("results.json").write_text(json.dumps(out, indent=1))
