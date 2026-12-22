"""How often is one of two equally good doctors ahead by 9 or more patients out of 76, by pure luck?

Real counts at the first stage (Science, 2026): AI 67.1% of 76 = 51, better doctor 55.3% = 42, other doctor 50.0% = 38.
Run:  python luck.py   (about 10 seconds, writes luck.json)
"""
import json
from pathlib import Path

import numpy as np

PATIENTS, AI, DOCTORS = 76, 51, (42, 38)
GAP = AI - max(DOCTORS)
SKILL = 0.6      # both doctors are right for 60% of all patients
TRIES = 100_000


def share_ahead(patients, gap, spread, rng):
    """Share of tries in which one doctor leads by at least `gap`.

    spread=None: all patients are equally hard. Otherwise, some patients are easy for both doctors and some are hard for both; the
    smaller the number, the bigger the differences between patients.
    """
    hits = 0
    for _ in range(TRIES // 10_000):
        size = (10_000, patients)
        p = SKILL if spread is None else rng.beta(SKILL * spread, (1 - SKILL) * spread, size)
        a, b = (rng.random(size) < p).sum(1), (rng.random(size) < p).sum(1)
        hits += int((abs(a - b) >= gap).sum())
    return hits / TRIES


if __name__ == "__main__":
    rng = np.random.default_rng(17)
    out = {"patients": PATIENTS, "gap": GAP, "tries": TRIES,
           "equally hard": share_ahead(PATIENTS, GAP, None, rng),
           "some harder": share_ahead(PATIENTS, GAP, 2, rng),
           "some much harder": share_ahead(PATIENTS, GAP, 1, rng),
           "ten times the patients": share_ahead(PATIENTS * 10, GAP * 10, None, rng)}
    Path(__file__).with_name("luck.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
