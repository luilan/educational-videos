"""The plan. For each kind of case: the quick answer (what people often do) and the detective's answer. Both give an estimate and a 95% range, or None for "the data can't tell".
Verdict: "works" if the range is above 0, "harms" if it's below 0, "no clear effect" if 0 is inside.

  tea      quick: with tea against without.               detective: the same, with the score from before held equal (episodes 2 and 10)
  course   quick: those who finished against no course.   detective: the groups as the coin made them, everybody counted (4 and 9)
  apps     quick: the best of the 20 in the first round.  detective: only the second round, with new people (7)
  coach    quick: before and after, with coach.           detective: with coach against without, in the same year (8)
  towns    quick: blue, before and after.                 detective: the change minus the change of orange. But first the check: if the gap already grows before, "can't tell" (12)
  vitamin  quick: with vitamin against without.           detective: "can't tell": they chose themselves, and nothing from before is known (2)
"""
import numpy as np


def line(y, *cols):
    """Least squares: effect of the first column with the others held equal, and its 95% range."""
    X = np.column_stack([np.ones(len(y)), *[np.asarray(c, float) for c in cols]])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    s = np.sqrt(r @ r / (len(y) - X.shape[1]) * np.linalg.inv(X.T @ X)[1, 1])
    return float(b[1]), float(b[1] - LIM(len(y) - X.shape[1]) * s), float(b[1] + LIM(len(y) - X.shape[1]) * s)


def LIM(df):
    return 2.228 if df == 10 else 1.96 + 2.5 / df            # 95% limit of the t distribution (10 degrees of freedom: from the table)


def gap_grows(d):
    """Does the gap between the towns already grow (or shrink) in the 8 years before? 5% limit, 6 degrees of freedom."""
    gap = (d["blue"] - d["orange"])[d["year"] < 0]
    (m, _), cov = np.polyfit(np.arange(8), gap, 1, cov=True)
    return bool(abs(m) / np.sqrt(cov[0, 0]) > 2.447)


def quick(kind, d):
    if kind == "tea":
        return line(d["after"], d["tea"])
    if kind == "course":
        k = d["finished"] | ~d["course"]
        return line(d["test"][k], d["course"][k])
    if kind == "apps":
        k = d["app"] == d["best"]
        return line(d["test"][k], d["used"][k])
    if kind == "coach":
        x = (d["year 2"] - d["year 1"])[d["coach"]]
        h = LIM(len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
        return float(x.mean()), float(x.mean() - h), float(x.mean() + h)
    if kind == "towns":
        return line(d["blue"], d["year"] >= 0)
    return line(d["after"], d["vitamin"])


def detective(kind, d):
    if kind == "tea":
        return line(d["after"], d["tea"], d["before"])
    if kind == "course":
        return line(d["test"], d["course"])
    if kind == "apps":
        return line(d["test again"], d["used again"])
    if kind == "coach":
        return line(d["year 2"], d["coach"])
    if kind == "towns":
        return None if gap_grows(d) else line(d["blue"] - d["orange"], d["year"] >= 0)
    return None


def verdict(a):
    return "can't tell" if a is None else "works" if a[1] > 0 else "harms" if a[2] < 0 else "no clear effect"


def right(a, truth):
    """Is the truth in the range, and is the verdict right? ("no clear effect" is right only if the truth is 0)"""
    v = verdict(a)
    return (a is not None and a[1] <= truth <= a[2]), v == ("works" if truth > 0 else "harms" if truth < 0 else "no clear effect")
