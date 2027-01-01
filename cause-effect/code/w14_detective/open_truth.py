"""python open_truth.py: opens truth.json. Checks the fingerprint, makes the six cases again from the seed, and compares the answers with the truth. Writes results.json."""
import hashlib
import json
from pathlib import Path

from detective import right
from seal import cases

H = Path(__file__).parent
if __name__ == "__main__":
    T = json.loads((H / "truth.json").read_text())
    assert hashlib.sha256((H / "truth.json").read_bytes()).hexdigest() == (H / "seal.txt").read_text().strip(), "the truth was changed"
    D, E = cases(int(T["seed"]))
    assert D == json.loads((H / "cases.json").read_text()) and E == T["truth"], "the cases were changed"
    A = json.loads((H / "answers.json").read_text())
    for k, a in A.items():
        a["truth"] = E[k]
        for w in ("quick", "detective"):
            a[f"{w}: truth in the range"], a[f"{w}: right"] = right(a[w], E[k])
        print(f"{k:9} truth {E[k]:6.1f} | quick: {a['quick says']:16} {'right' if a['quick: right'] else 'WRONG':6} | detective: {a['detective says']:16} {'right' if a['detective: right'] else ('-' if a['detective'] is None else 'WRONG')}")
    (H / "results.json").write_text(json.dumps(A))
