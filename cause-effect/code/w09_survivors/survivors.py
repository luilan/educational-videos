"""python survivors.py: what you see is what's left. Writes results.json.

1. Planes: a made-up air force. Every plane has four areas of equal size, and bullets hit them equally often. A hit in the engine brings a plane down in half of the cases, a hit elsewhere in 5%. We count the holes in the planes that come home.
   (The idea is from Abraham Wald's work on planes in 1943. The numbers here are ours.)
2. Shops: 10,000 made-up shops start with 100 (thousand). Half are careful, half are bold. Every year, the money changes by chance: careful shops typically by 10%, bold ones by 40%. Bold ones lose 4% a year on average. Under 50, a shop closes for good.
   After ten years we look at the winners, as a magazine would. Then at everybody who started.
"""
import json
from pathlib import Path

import numpy as np

AREAS = ("engine", "cockpit", "wings", "tail")
KILL = np.array([0.50, 0.05, 0.05, 0.05])


def planes(g, n, armor=None):
    """Hits per plane and area, and who comes home. `armor`: hits in this area do half of the harm."""
    k = KILL.copy()
    if armor is not None:
        k[armor] /= 2
    h = g.poisson(0.75, (n, 4))
    return h, g.random(n) < np.prod((1 - k) ** h, 1)


def shops(g, n=10000, years=10):
    bold = np.arange(n) % 2 == 1
    m, alive, path = np.full(n, 100.0), np.ones(n, bool), [np.full(n, 100.0)]
    for _ in range(years):
        r = np.where(bold, g.normal(-0.04, 0.40, n), g.normal(0.0, 0.10, n))
        m = np.where(alive, m * np.maximum(1 + r, 0), m)
        path.append(np.where(alive, m, np.nan))           # the year of closing is still in the path
        alive &= m >= 50
    return bold, alive, m, np.array(path)


if __name__ == "__main__":
    g, out = np.random.default_rng(9), {}
    h, home = planes(g, 200000)
    out["planes"] = {"come home": float(home.mean()), "holes per area, all planes": dict(zip(AREAS, h.mean(0).tolist())), "holes per area, planes at home": dict(zip(AREAS, h[home].mean(0).tolist())),
                     "share of the holes at home": dict(zip(AREAS, (h[home].sum(0) / h[home].sum()).tolist())), "armor: come home": {a: float(planes(g, 200000, i)[1].mean()) for i, a in enumerate(AREAS)}}
    print(json.dumps(out["planes"], indent=1))
    R = []
    for _ in range(300):
        b, alive, m, _ = shops(g)
        top = np.argsort(np.where(alive, m, 0))[-100:]
        end = np.where(alive, m, 0)                       # a closed shop: the money is gone
        R.append([b[top].mean(), m[top].mean(), b[alive].mean(), (~alive[b]).mean(), (~alive[~b]).mean(), m[alive & b].mean(), m[alive & ~b].mean(), end[b].mean(), end[~b].mean(), (end[b] > 100).mean(), (end[~b] > 100).mean(), np.median(end[b]), np.median(end[~b])])
    out["shops"] = dict(zip(("bold among the best 100", "money of the best 100", "bold among the survivors", "bold: closed", "careful: closed", "bold survivors: money", "careful survivors: money", "all bold: money", "all careful: money", "all bold: more than at the start", "all careful: more than at the start", "all bold: middle", "all careful: middle"), np.mean(R, 0).tolist()))
    print(json.dumps(out["shops"], indent=1))
    # on screen: the first 120 planes of seed 90 and the first 60 shops of seed 91
    h, home = planes(np.random.default_rng(90), 120)
    out["120 planes"] = {"hits": h.tolist(), "home": home.tolist()}
    b, alive, m, path = shops(np.random.default_rng(91), 60)
    out["60 shops"] = {"bold": b.tolist(), "path": [[None if np.isnan(v) else round(float(v), 1) for v in row] for row in path.T]}
    print("120 planes", home.sum(), h.sum(0), h[home].sum(0), "| 60 shops closed: bold", (~alive[b]).sum(), "careful", (~alive[~b]).sum(), "best 5 bold:", b[np.argsort(np.where(alive, m, 0))[-5:]].sum(), np.sort(np.where(alive, m, 0))[-5:].round())
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
