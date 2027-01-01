"""python many.py [WORLDS] [SEED]: how good are the two ways in many new worlds? Writes many.json."""
import json
import sys
from pathlib import Path

import numpy as np

from detective import detective, quick, right
from worlds import KINDS, MAKE

n, seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2000, int(sys.argv[2]) if len(sys.argv) > 2 else 14
out = {}
for i, k in enumerate(KINDS):
    g, Q, D = np.random.default_rng([seed, i]), [], []
    for _ in range(n):
        d, e = MAKE[k](g)
        q, a = quick(k, d), detective(k, d)
        Q.append((*right(q, e), q[1] > 0 and e == 0, e == 0))
        D.append((a is None, *right(a, e), a is not None and (a[1] > 0 or a[2] < 0) and e == 0, e == 0))
    Q, D = np.array(Q, float), np.array(D, float)
    said = D[:, 0] == 0
    out[k] = {"quick: truth in the range": Q[:, 0].mean(), "quick: right verdict": Q[:, 1].mean(), "quick: 'works' if the truth is 0": Q[Q[:, 3] == 1, 2].mean(), "detective: can't tell": D[:, 0].mean(),
              "detective: truth in the range": D[said, 1].mean() if said.any() else None, "detective: right verdict": D[said, 2].mean() if said.any() else None, "detective: effect found if the truth is 0": D[said & (D[:, 4] == 1), 3].mean() if said.any() else None}
    print(k, {a: None if v is None else round(float(v), 3) for a, v in out[k].items()})
said = {k: 1 - out[k]["detective: can't tell"] for k in KINDS}
mean = lambda c: sum(said[k] * out[k][c] for k in KINDS if said[k] > 0) / sum(said.values())
out["together"] = {"quick: truth in the range": np.mean([out[k]["quick: truth in the range"] for k in KINDS]), "quick: right verdict": np.mean([out[k]["quick: right verdict"] for k in KINDS]),
                   "detective: can't tell": 1 - np.mean(list(said.values())), "detective: truth in the range": mean("detective: truth in the range"), "detective: right verdict": mean("detective: right verdict")}
print("together", {a: round(float(v), 3) for a, v in out["together"].items()})
Path(__file__).with_name("many.json").write_text(json.dumps({"worlds": n, "seed": seed, **out}))
