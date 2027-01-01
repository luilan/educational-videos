"""python twin.py: before and after, with a twin (difference in differences). Writes results.json.

1. A toy world: the library of the blue town opens on Sundays, too. The truth: +15 visitors per day. The orange town changes nothing.
   Three ways to measure, in 2,000 worlds: before and after; side by side; the change of blue minus the change of orange.
2. Twins that drift apart: Sundays bring nothing, but blue has grown faster all the time. The check: does the gap already grow in the years before?
3. London, 1849 and 1854: John Snow, On the Mode of Communication of Cholera, 2nd ed. 1855, Table XII (deaths), and his paper of 1856, Table VI (people with each water). Both checked at the text.
"""
import json
from pathlib import Path

import numpy as np

BEFORE, AFTER = 8, 4
# area: deaths 1849, deaths 1854 (to 21 October), people in 1854 with water from Southwark and Vauxhall, from Lambeth
ONLY = {"St. Saviour": (283, 371, 16337, 898), "St. Olave": (157, 161, 8745, 0), "St. John, Horsleydown": (192, 148, 9360, 0), "St. James, Bermondsey": (249, 362, 23173, 693), "St. Mary Magdalen": (259, 244, 17258, 0), "Leather Market": (226, 237, 14003, 1092),
        "Rotherhithe": (352, 282, 12218, 0), "Wandsworth": (97, 59, 907, 94), "Battersea": (111, 171, 6276, 276), "Putney": (8, 9, 74, 0), "Camberwell": (235, 240, 9139, 639), "Peckham": (92, 174, 5438, 392)}
BOTH = {"Christchurch": (256, 113, 2915, 13234), "Kent Road": (267, 174, 12630, 3997), "Borough Road": (312, 270, 8937, 6672), "London Road": (257, 93, 2872, 11497), "Trinity": (318, 210, 10132, 8370), "St. Peter, Walworth": (446, 388, 14274, 10724),
        "St. Mary, Newington": (143, 92, 2983, 5484), "Waterloo 1": (193, 58, 3548, 11939), "Waterloo 2": (243, 117, 7171, 12533), "Lambeth Church 1": (215, 49, 3113, 15878), "Lambeth Church 2": (544, 193, 7868, 16023), "Kennington 1": (187, 303, 15775, 2708),
        "Kennington 2": (153, 142, 7874, 5620), "Brixton": (81, 48, 1922, 9356), "Clapham": (114, 165, 6747, 134), "St. George, Camberwell": (176, 132, 4295, 5437)}


def world(g, effect=15.0, drift=0.0):
    """Visitors per day in 12 years. What moves both towns: a slow rise, and good and bad years. Plus a little chance for each town alone."""
    t = np.arange(BEFORE + AFTER)
    common = 6 * t + np.cumsum(g.normal(0, 8, len(t)))
    after = t >= BEFORE
    return 200 + common + drift * t + effect * after + g.normal(0, 4, len(t)), 140 + common + g.normal(0, 4, len(t)), after


def three(b, o, a):
    return b[a].mean() - b[~a].mean(), b[a].mean() - o[a].mean(), (b[a].mean() - b[~a].mean()) - (o[a].mean() - o[~a].mean())


def gap_grows(b, o, a):
    """The check: slope of the gap in the years before, and its size compared with its own uncertainty."""
    t, d = np.arange(BEFORE), (b - o)[~a]
    (m, c), cov = np.polyfit(t, d, 1, cov=True)
    return m, abs(m) / np.sqrt(cov[0, 0]) > 2.447          # 5% limit of the t distribution with 6 degrees of freedom


if __name__ == "__main__":
    out, NAMES = {}, ("before and after", "side by side", "with the twin")
    for name, kw in (("twins", {}), ("drift", {"effect": 0.0, "drift": 3.0})):
        g = np.random.default_rng(12)
        W = [world(g, **kw) for _ in range(2000)]
        M = np.array([three(*w) for w in W])
        out[name] = {k: {"average": float(v.mean()), "middle 95%": np.quantile(v, [.025, .975]).tolist()} for k, v in zip(NAMES, M.T)}
        out[name]["the check finds a growing gap"] = float(np.mean([gap_grows(*w)[1] for w in W]))
    for name, kw in (("screen", {}), ("screen drift", {"effect": 0.0, "drift": 3.0})):
        b, o, a = world(np.random.default_rng(120), **kw)
        out[name] = {"blue": b.tolist(), "orange": o.tolist(), "three": dict(zip(NAMES, map(float, three(b, o, a)))), "means": [float(x) for x in (b[~a].mean(), b[a].mean(), o[~a].mean(), o[a].mean())], "slope of the gap before": float(gap_grows(b, o, a)[0]), "gap grows": bool(gap_grows(b, o, a)[1])}
    A, B = np.array(list(ONLY.values()), float), np.array(list(BOTH.values()), float)
    a0, a1, b0, b1 = A[:, 0].sum(), A[:, 1].sum(), B[:, 0].sum(), B[:, 1].sum()
    every = {**ONLY, **BOTH}
    share, ch = {k: v[3] / (v[2] + v[3]) for k, v in every.items()}, {k: v[1] / v[0] for k, v in every.items()}
    big = [k for k in every if every[k][0] >= 50]
    out["London"] = {"only orange": [a0, a1], "both": [b0, b1], "change only orange": a1 / a0 - 1, "change both": b1 / b0 - 1, "expected": b0 * a1 / a0, "fewer than expected": 1 - b1 / (b0 * a1 / a0), "share of blue water": share, "1854 / 1849": ch,
                     "correlation of share and log change": float(np.corrcoef([share[k] for k in big], [np.log(ch[k]) for k in big])[0, 1]), "areas": len(big)}
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
    print(json.dumps({k: v for k, v in out.items()}, indent=1))
