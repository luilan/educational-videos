"""python solve.py: the quick answers and the detective's answers for the six sealed cases. Writes answers.json. Doesn't know the truth."""
import json
from pathlib import Path

import numpy as np

from detective import detective, quick, verdict
from worlds import KINDS

H = Path(__file__).parent
if __name__ == "__main__":
    D, out = json.loads((H / "cases.json").read_text()), {}
    for k in KINDS:
        d = {c: (np.array(v) if isinstance(v, list) else v) for c, v in D[k].items()}
        q, a = quick(k, d), detective(k, d)
        out[k] = {"quick": q, "quick says": verdict(q), "detective": a, "detective says": verdict(a)}
        print(f"{k:9} quick {q[0]:6.1f} ({q[1]:.1f} to {q[2]:.1f}) {verdict(q):16} detective", "can't tell" if a is None else f"{a[0]:6.1f} ({a[1]:.1f} to {a[2]:.1f}) {verdict(a)}")
    (H / "answers.json").write_text(json.dumps(out))
