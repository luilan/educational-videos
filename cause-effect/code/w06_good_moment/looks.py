"""python looks.py: two buttons that are exactly equal. How often does one "win", if we look at the numbers again and again? Writes results.json.

A made-up shop. 20,000 visitors, a coin sends each to the blue or the orange button (10,000 each). In 10% of the visits, somebody clicks.
"Winner": the difference is so large that chance alone makes it in fewer than 5 of 100 tests, for ONE look (|z| > 1.96).
Peeking: look at equal steps, and stop at the first winner. The stricter limits are found by simulation, on other random numbers than the test.
"""
import json
from pathlib import Path

import numpy as np

EACH, STEPS, TESTS = 10000, 1000, 20000            # visitors for each button; steps of 10 visitors each
LOOKS = (1, 2, 5, 10, 20, 100, 1000)


def z_paths(g, a=0.10, b=0.10, tests=TESTS):
    """z of the difference orange minus blue after each step, for many tests."""
    n = EACH // STEPS
    A = g.binomial(n, a, (tests, STEPS)).cumsum(1, dtype=np.int32)
    B = g.binomial(n, b, (tests, STEPS)).cumsum(1, dtype=np.int32)
    m = n * np.arange(1, STEPS + 1)
    p = (A + B) / (2 * m)
    se = np.sqrt(np.maximum(p * (1 - p) * 2 / m, 1e-12))
    return ((B - A) / m / se).astype(np.float32), ((B - A) / m).astype(np.float32)


at = lambda k: np.arange(1, k + 1) * (STEPS // k) - 1       # the steps at which we look


def stop(z, d, k, limit):
    """Look k times, stop at the first |z| over the limit."""
    i = at(k)
    hit = np.abs(z[:, i]) > limit
    won = hit.any(1)
    first = np.where(won, i[hit.argmax(1)], STEPS - 1)
    r = np.arange(len(z))
    return won, z[r, first], d[r, first], (first + 1) * (2 * EACH // STEPS)


if __name__ == "__main__":
    out = {}
    z0, _ = z_paths(np.random.default_rng(60))
    limit = {k: float(np.quantile(np.abs(z0[:, at(k)]).max(1), 0.95)) for k in LOOKS}
    limit[1] = 1.96                                            # one look: the usual limit
    out["strict limit"] = limit
    del z0
    z, d = z_paths(np.random.default_rng(6))
    z2, d2 = z_paths(np.random.default_rng(7), b=0.115)
    for k in LOOKS:
        row = {}
        for name, L in (("limit 1.96", 1.96), ("strict", limit[k])):
            w, _, _, _ = stop(z, d, k, L)
            w2, s2, e2, v2 = stop(z2, d2, k, L)
            ok = w2 & (s2 > 0)
            row[name] = {"false winners": float(w.mean()), "finds a real difference": float(ok.mean()), "visitors, real difference": float(v2.mean()), "visitors, middle": float(np.median(v2)), "reported difference": float(e2[ok].mean())}
        out[k] = row
        print(k, "limit", round(limit[k], 2), {n: {i: round(j, 4) for i, j in r.items()} for n, r in row.items()})
    ends = np.abs(z[:, -1]) > 1.96
    w = stop(z, d, 100, 1.96)[0]
    out["100 looks: winners that are gone at the end"] = float((w & ~ends).sum() / w.sum())
    print("gone at the end", round(out["100 looks: winners that are gone at the end"], 3))
    # the tests in the video: the first twenty of the 20,000, not chosen
    out["twenty"] = {"z": np.round(z[:20, at(100)], 2).tolist(), "first": [int(v) for v in stop(z[:20], d[:20], 100, 1.96)[3]], "won": [bool(v) for v in w[:20]], "end": [bool(v) for v in ends[:20]]}
    print("twenty: winners with 100 looks", sum(out["twenty"]["won"]), "at the end", sum(out["twenty"]["end"]), [(i, f) for i, (f, v) in enumerate(zip(out["twenty"]["first"], out["twenty"]["won"])) if v])
    Path(__file__).with_name("results.json").write_text(json.dumps(out))
