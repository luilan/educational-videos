"""python count.py: the numbers of the video, from runs_haiku.jsonl and runs_sonnet.jsonl. Writes results.json."""
import json
import re
from pathlib import Path

from undo import CELLS, HOWS, case, score

HERE = Path(__file__).parent
WARN = re.compile(r"assum|inference|please check|want to check|worked out from|doesn't show|only the (numbers|values)|let me know|tell me|if (the|those|these|any|you)", re.I)
out = {}
for m in ("haiku", "sonnet"):
    rows = [json.loads(l) for l in (HERE / f"runs_{m}.jsonl").read_text().splitlines()]
    out[m] = {"cost": sum(r["cost"] for r in rows)}
    for how in HOWS:
        S = [(case(r["id"]), score(case(r["id"]), r["text"]), r) for r in rows if r["how"] == how]
        n = {"sheets": len(S), "all right": sum(set(s.values()) == {"right"} for _, s, _ in S), "a wrong number": sum(bool({"old", "other"} & set(s.values())) for _, s, _ in S)}
        for kind in (True, False):
            v = [s[c] for k, s, _ in S for c in k["made"] if k["made"][c] == kind]
            n["made from guests" if kind else "fixed"] = {"right": v.count("right"), "asked": v.count("ask"), "wrong": v.count("old") + v.count("other")}
        n["certain cells wrong"] = sum(s[c] != "right" for _, s, _ in S for c in ("guests", "music"))
        n["wrong sheets with a warning in the text"] = sum(bool({"old", "other"} & set(s.values())) and bool(WARN.search(r["text"])) for _, s, r in S)
        if how.startswith("own"):
            # a log line is "only numbers" if nothing is left after the cell, the two values and signs are taken away
            bare = lambda k, r: sum(not re.sub(r"[\d.\s:→>*\-–=,]|to|from|changed|updated|set|" + "|".join(CELLS), "", l.lower()) for l in r["log"].split("\n") if any(c in l.lower() for c in k["made"]))
            n["logs where a later number has no words"] = sum(bare(k, r) > 0 for k, _, r in S)
        out[m][how] = n
        print(m, how, n)
    print()
(HERE / "results.json").write_text(json.dumps(out, indent=1))
