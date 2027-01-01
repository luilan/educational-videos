"""python seal.py TRUTH.json: makes the six cases with a secret seed. Writes cases.json (the data) and seal.txt (the fingerprint of the truth file, SHA-256).
The truth file holds the secret seed and the six true effects. It stays out of the repository until the answers are online."""
import hashlib
import json
import secrets
import sys
from pathlib import Path

import numpy as np

from worlds import KINDS, MAKE

H = Path(__file__).parent


def cases(seed):
    D, E = {}, {}
    for i, k in enumerate(KINDS):
        d, E[k] = MAKE[k](np.random.default_rng([seed, i]))
        D[k] = {c: (v.tolist() if isinstance(v, np.ndarray) else v) for c, v in d.items()}
    return D, E


if __name__ == "__main__":
    t = Path(sys.argv[1])
    assert not t.exists() and not (H / "cases.json").exists(), "already sealed"
    seed = secrets.randbits(100)
    D, E = cases(seed)
    t.write_text(json.dumps({"seed": str(seed), "truth": E}))
    (H / "cases.json").write_text(json.dumps(D))
    (H / "seal.txt").write_text(hashlib.sha256(t.read_bytes()).hexdigest() + "\n")
    print("sealed:", (H / "seal.txt").read_text())
