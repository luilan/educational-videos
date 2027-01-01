"""python count.py: the numbers of the video from answers_*.json and judged.json. Writes results.json."""
import json
import re
from collections import Counter
from pathlib import Path

from stories import TRAPS

WAYS = ("head", "head+", "news", "news+", "direct")
H = Path(__file__).parent
J, out = json.loads((H / "judged.json").read_text()) + json.loads((H / "judged_head+.json").read_text()), {}
for m in ("haiku", "sonnet"):
    D = [r for r in json.loads((H / f"answers_{m}.json").read_text()) if r["way"] == "direct"]
    for r in D:
        r["judge"] = re.search(r'"good_evidence"\s*:\s*"(yes|no)"', r["answer"]).group(1)
    R = [r for r in J if r["model"] == m] + D
    out[m] = {w: {k: dict(Counter(r["judge"] for r in R if r["way"] == w and r["clean"] == c)) for k, c in (("trap", False), ("clean", True))} for w in WAYS}
    out[m]["by trap"] = {w: {t: dict(Counter(r["judge"] for r in R if r["way"] == w and not r["clean"] and r["trap"] == t)) for t in TRAPS} for w in WAYS}
(H / "results.json").write_text(json.dumps(out))
if __name__ == "__main__":
    for m in out:
        for w in WAYS:
            print(m, w, out[m][w])
            print("    ", {t: "".join(f"{k}{v} " for k, v in sorted(c.items())) for t, c in out[m]["by trap"][w].items()})
