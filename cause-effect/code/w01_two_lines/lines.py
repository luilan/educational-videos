"""python lines.py: how often do two lines that have nothing to do with each other look related? Writes results.json.

1. Pairs of chance walks: every step is a coin-like random number, and a line adds up its steps. No line knows about the other. Compared with plain noise (each point new, no adding up).
2. The hunt: the real number of bikes rented in Washington in each month of 2011. We make 1,000 chance walks, and keep the one that fits best. Then we look at 2012, which the hunt never saw. Repeated 2,000 times.
3. The repair: compare the changes from month to month instead of the levels.
Correlation = Pearson's r: 1 means up and down together, -1 means opposite, 0 means no straight-line relation.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parents[3] / "classic-ml" / "code"))
from data import bikes

rng = np.random.default_rng(1)
N = 20000


def r(a, b):
    """Correlation along the last axis."""
    a, b = a - a.mean(-1, keepdims=True), b - b.mean(-1, keepdims=True)
    return (a * b).sum(-1) / np.sqrt((a * a).sum(-1) * (b * b).sum(-1))


out = {"pairs": {}}
for n in (12, 24, 50, 100, 1000):
    a, b = rng.normal(size=(2, N if n < 1000 else 5000, n))
    A, B = a.cumsum(-1), b.cumsum(-1)
    row = {}
    for name, c in (("noise", r(a, b)), ("walks", r(A, B)), ("changes of the walks", r(np.diff(A), np.diff(B)))):
        row[name] = {f"over {t}": float((np.abs(c) > t).mean()) for t in (.5, .7, .8, .9)} | {"middle": float(np.median(np.abs(c)))}
    out["pairs"][n] = row
    print(n, {k: {i: round(j, 3) for i, j in v.items()} for k, v in row.items()})
# the twelve pairs that the video shows: the first twelve of this seed, not chosen
g = np.random.default_rng(12)
a, b = g.normal(size=(2, 12, 50)).cumsum(-1)
out["twelve"] = {"a": np.round(a, 2).tolist(), "b": np.round(b, 2).tolist(), "r": r(a, b).tolist()}
print("twelve", np.round(r(a, b), 2))

# the hunt. The sealed weeks of the series Classic Machine Learning were opened in its last episode, so all 24 months can be used now.
m = np.zeros(24)
for h in bikes(sealed=True):
    m[(h["day"].year - 2011) * 12 + h["day"].month - 1] += h["bikes"]
out["bikes"] = m.tolist()
t, hours = np.zeros(24), np.zeros(24)
for h in bikes(sealed=True):
    k = (h["day"].year - 2011) * 12 + h["day"].month - 1
    t[k] += h["temp"] * 47 - 8
    hours[k] += 1
t /= hours
print("bikes", m.astype(int), "temperature", t.round(1))
out["temperature"] = {"values": t.tolist(), "2011": float(r(t[:12], m[:12])), "2012": float(r(t[12:], m[12:])), "changes": float(r(np.diff(t), np.diff(m)))}
print("temperature", {k: v for k, v in out["temperature"].items() if k != "values"})
first, second = m[:12], m[12:]


def hunt(g, many):
    """The best of `many` chance walks for the first year, and how it does in the second."""
    w = g.normal(size=(many, 24)).cumsum(-1)
    c = r(w[:, :12], first)
    i = int(np.abs(c).argmax())
    return w[i] * np.sign(c[i]), abs(float(c[i])), float(r(w[i, 12:], second) * np.sign(c[i])), float(r(np.diff(w[i]), np.diff(m)) * np.sign(c[i]))


for many in (1, 10, 100, 1000):
    H = [hunt(rng, many)[1:] for _ in range(2000 if many < 1000 else 1000)]
    f, s, d = np.array(H).T
    out.setdefault("hunt", {})[many] = {"2011": float(np.median(f)), "2012": float(np.median(s)), "2012 is over 0.7": float((s > .7).mean()), "2012 below 0": float((s < 0).mean()), "changes": float(np.median(d))}
    print(many, {k: round(v, 3) for k, v in out["hunt"][many].items()})
w, f, s, d = hunt(np.random.default_rng(7), 1000)
out["one hunt"] = {"walk": w.tolist(), "2011": f, "2012": s, "changes": d}
print("one hunt", round(f, 3), round(s, 3), round(d, 3))
Path(__file__).with_name("results.json").write_text(json.dumps(out))
