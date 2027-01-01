"""python snow.py: two water companies in the same streets, London 1854. Writes results.json.

Sources, both checked at the text (public domain):
- John Snow, On the Mode of Communication of Cholera, 2nd edition, 1855: Tables VIII and IX (deaths of the first seven weeks, 9 July to 26 August 1854).
- John Snow, Cholera and the Water Supply in the South Districts of London in 1854, Journal of Public Health, October 1856: Table I (people supplied by each company in each sub-district).

1. Table IX: all houses of both companies.
2. Only the 15 sub-districts in which both companies supplied at least 1,000 people.
3. A toy town where the water does nothing, but the families choose the company themselves. And the same town with a coin.
"""
import json
from pathlib import Path

import numpy as np

IX = {"Southwark and Vauxhall": (40046, 1263), "Lambeth": (26107, 98), "Rest of London": (256423, 1422)}
# sub-district: people with water from Southwark and Vauxhall, from Lambeth; cholera deaths of the first seven weeks in houses with each water
SUB = {"Christchurch": (2915, 13234, 11, 13), "Kent Road": (12630, 3997, 52, 5), "Borough Road": (8937, 6672, 61, 7), "London Road": (2872, 11497, 21, 8), "Trinity": (10132, 8370, 52, 6),
       "St. Peter, Walworth": (14274, 10724, 84, 4), "St. Mary, Newington": (2983, 5484, 19, 1), "Waterloo 1": (3548, 11939, 9, 1), "Waterloo 2": (7171, 12533, 25, 8), "Lambeth Church 1": (3113, 15878, 6, 9),
       "Lambeth Church 2": (7868, 16023, 34, 13), "Kennington 1": (15775, 2708, 63, 5), "Kennington 2": (7874, 5620, 34, 3), "Brixton": (1922, 9356, 5, 2), "St. George, Camberwell": (4295, 5437, 30, 9)}


def town(g, n, coin):
    """Water does nothing. Crowded homes get sick more often, and (without a coin) buy the cheap water more often."""
    crowd = g.normal(0, 1, n)                                          # people per room, in steps around the average
    blue = g.random(n) < (0.5 if coin else 1 / (1 + np.exp(1.2 * crowd)))     # the good water
    sick = g.random(n) < np.minimum(0.03 * np.exp(0.7 * crowd), 1)
    return 2 + 0.5 * crowd, blue, sick


if __name__ == "__main__":
    out = {"table IX": {k: {"houses": h, "deaths": d, "per 10,000 houses": 10000 * d / h} for k, (h, d) in IX.items()}}
    (h1, d1), (h2, d2) = IX["Southwark and Vauxhall"], IX["Lambeth"]
    out["if the water didn't matter: deaths with Lambeth water"] = (d1 + d2) * h2 / (h1 + h2)
    A = np.array(list(SUB.values()), float)
    r1, r2 = 1e4 * A[:, 2] / A[:, 0], 1e4 * A[:, 3] / A[:, 1]
    tot = A[:, 0] + A[:, 1]
    mh = (A[:, 2] * A[:, 1] / tot).sum() / (A[:, 3] * A[:, 0] / tot).sum()        # Mantel-Haenszel: the ratio within the same places
    boot = []
    g = np.random.default_rng(11)
    for _ in range(10000):                      # draw the 15 places again, with replacement
        B = A[g.integers(0, 15, 15)]
        t = B[:, 0] + B[:, 1]
        boot.append((B[:, 2] * B[:, 1] / t).sum() / (B[:, 3] * B[:, 0] / t).sum())
    out["same places"] = {"per 10,000 people": {k: [float(a), float(b)] for k, a, b in zip(SUB, r1, r2)}, "higher with Southwark and Vauxhall": int((r1 > r2).sum()), "people": A[:, :2].sum(0).tolist(), "deaths": A[:, 2:].sum(0).tolist(),
                          "together, per 10,000": [float(1e4 * A[:, 2].sum() / A[:, 0].sum()), float(1e4 * A[:, 3].sum() / A[:, 1].sum())], "ratio in the same places": float(mh), "range": np.quantile(boot, [.025, .975]).tolist(), "15 heads in a row: one in": 2 ** 15}
    for coin in (False, True):
        R = []
        for _ in range(500):
            c, b, s = town(g, 20000, coin)
            q = np.digitize(c, np.quantile(c, np.arange(.05, 1, .05)))             # 20 groups of homes that are about equally crowded
            w = np.bincount(q)
            r = [1000 * (np.bincount(q, s & m) / np.bincount(q, m) * w).sum() / len(c) for m in (b, ~b)]
            R.append([1000 * s[b].mean(), 1000 * s[~b].mean(), c[b].mean(), c[~b].mean(), *r])
        out["toy town, " + ("coin" if coin else "families choose")] = dict(zip(("sick per 1,000: blue", "orange", "people per room: blue", "people per room: orange", "equally crowded: blue", "equally crowded: orange"), np.mean(R, 0).tolist()))
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
    print(json.dumps(out, indent=1))
