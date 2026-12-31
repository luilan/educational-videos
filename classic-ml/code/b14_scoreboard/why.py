"""python why.py: questions that we asked AFTER opening the closed weeks. So these are explanations, not a fair contest. Writes why.json.

Memory: the bigger language model answers all days again, in two changed versions of the text.
  times 1.7    every known number of bikes is multiplied by 1.7, and its answers are divided by 1.7
  no date      the columns month and day number are left out, so that the text doesn't say which days these are
Where: the error by week, by temperature and by kind of day.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path[:0] = [str(HERE.parent / d) for d in ("", "b03_better_columns", "b05_yes_or_no", "b08_twenty_questions", "b13_neural")]
import reader
from columns import draws, temp
from data import SEALED, bikes

R = json.loads((HERE / "results.json").read_text())
rows = bikes(sealed=True)
known, new = [r for r in rows if r["day"] < SEALED], [r for r in rows if r["day"] >= SEALED]
y, D = np.array(R["truth"]), draws(new)
by = {}
for i, r in enumerate(new):
    by.setdefault(r["day"], []).append(i)


def no_date(text):
    """Cut the 7th and 8th column (month, day number) out of every row."""
    out = []
    for l in text.split("\n"):
        p = l.split(",")
        out.append(",".join(p[:6] + p[8:]) if len(p) in (8, 9) and (p[0] == "temperature" or p[0].replace(".", "").replace("-", "").isdigit()) else l)
    return "\n".join(out)


def ask(ix, how):
    t = reader.bikes(known, [new[i] for i in ix], "last two weeks", times=1.7 if how == "times 1.7" else 1)
    o = reader.ask(no_date(t) if how == "no date" else t, "sonnet", len(ix))
    return np.array(o["guesses"]) / (1.7 if how == "times 1.7" else 1), o["cost"]


if __name__ == "__main__":
    f = HERE / "why.json"
    out = json.loads(f.read_text()) if f.exists() else {}
    if "--show" in sys.argv:
        print(no_date(reader.bikes(known, [new[i] for i in by[new[0]["day"]]], "last two weeks"))[:600])
        sys.exit()
    for how in ("times 1.7", "no date"):
        if how not in out:
            with ThreadPoolExecutor(4) as ex:
                got = list(ex.map(lambda ix: ask(ix, how), by.values()))
            g = np.full(len(new), np.nan)
            for ix, (v, _) in zip(by.values(), got):
                g[ix] = v
            e = np.abs(g - y)
            out[how] = {"error": float(e.mean()), "range": np.percentile([e[d].mean() for d in D], [2.5, 97.5]).tolist(), "cost": sum(c for _, c in got), "guesses": np.round(g, 1).tolist()}
            f.write_text(json.dumps(out))
        print(how, {k: v for k, v in out[how].items() if k != "guesses"})
    G = {k: np.array(m["guesses"]) for k, m in R["methods"].items()}
    day = np.array([(r["day"] - SEALED).days for r in new])
    t = np.array([temp(r) for r in new])
    work = np.array([r["workday"] for r in new])
    feast = np.array([str(r["day"]) in ("2012-11-22", "2012-11-23") or str(r["day"]) >= "2012-12-24" for r in new])
    groups = {**{f"week {w + 1}": day // 7 == w for w in range(8)}, "colder than 5": t < 5, "5 to 10": (t >= 5) & (t < 10), "10 to 15": (t >= 10) & (t < 15), "15 and more": t >= 15,
              "holiday times": feast, "other workdays": (work == 1) & ~feast, "other free days": (work == 0) & ~feast}
    out["groups"] = {}
    names = ("bigger language model", "small language model", "boosting", "forest", "network", "line, better columns", "simple guess")
    for g, m in groups.items():
        out["groups"][g] = {"hours": int(m.sum()), "truth": float(y[m].mean()), **{n: [float(np.abs(G[n] - y)[m].mean()), float((G[n] - y)[m].mean())] for n in names}}
        print(f"{g:16} {m.sum():5} truth {y[m].mean():5.0f} ", "  ".join(f"{n[:12]} {np.abs(G[n] - y)[m].mean():4.0f} ({(G[n] - y)[m].mean():+4.0f})" for n in names))
    f.write_text(json.dumps(out))
