"""python holiday.py: also asked after opening the closed weeks. What if our methods get one more column: is this a holiday time? Adds to why.json.

Holiday time = Thanksgiving and the day after, and 24 December to 1 January. The known hours contain it once in 2011 (and 1 January 2011).
"""
import json
from datetime import date
from multiprocessing import Pool

import numpy as np

from final import HERE, one_net, one_tree
from boost import boost
from columns import draws
from data import SEALED, bikes
from network import wide
from tree import table

FEAST = {date(2011, 11, 24), date(2011, 11, 25), date(2012, 11, 22), date(2012, 11, 23)}
feast = lambda r: float(r["day"] in FEAST or (r["day"].month, r["day"].day) >= (12, 24) or (r["day"].month, r["day"].day) == (1, 1))

if __name__ == "__main__":
    rows = bikes(sealed=True)
    known, new = [r for r in rows if r["day"] < SEALED], [r for r in rows if r["day"] >= SEALED]
    y, D = np.array([r["bikes"] for r in new], float), draws(new)
    K, N = np.array([[feast(r)] for r in known]), np.array([[feast(r)] for r in new])
    print("known holiday hours", int(K.sum()), "new", int(N.sum()))
    (A, a), (B, _) = table(known), table(new)
    (V, v), (W, _) = wide(known), wide(new)
    A, B, V, W = np.c_[A, K], np.c_[B, N], np.c_[V, K], np.c_[W, N]
    with Pool(6) as pool:
        G = {"forest": np.mean([r[0] for r in pool.map(one_tree, [(A, a, B, s) for s in range(200)], chunksize=2)], 0),
             "network": np.mean([r[0] for r in pool.map(one_net, [(V, v, W, 32, s, "number", 30) for s in range(5)])], 0)}
    G["boosting"] = boost(A, a, B, 8, .03, 332)[1][-1]
    f = HERE / "why.json"
    out = json.loads(f.read_text())
    out["with a holiday column"] = {}
    f_ = N[:, 0] == 1
    G["bigger language model, no date"] = np.array(out["no date"]["guesses"])
    for k, g in G.items():
        e = np.abs(g - y)
        out["with a holiday column"][k] = {"error": float(e.mean()), "range": np.percentile([e[d].mean() for d in D], [2.5, 97.5]).tolist(), "holiday times": float(e[f_].mean()), "other days": float(e[~f_].mean())}
        print(k, out["with a holiday column"][k])
    f.write_text(json.dumps(out))
    R = json.loads((HERE / "results.json").read_text())["methods"]
    for k, m in R.items():
        e = np.abs(np.array(m["guesses"]) - y)
        print(f"{k:24} holiday {e[f_].mean():6.1f}  other {e[~f_].mean():6.1f}")
    s = np.abs(np.array(R["bigger language model"]["guesses"]) - y)
    for k in ("boosting", "forest", "network", "forest and network"):
        d = (np.abs(np.array(R[k]["guesses"]) - y) - s) * ~f_
        n = [d[x].sum() / (~f_)[x].sum() for x in D]
        print("other days:", k, "worse than the language model by", round(d.sum() / (~f_).sum(), 1), np.round(np.percentile(n, [2.5, 97.5]), 1))
