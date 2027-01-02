"""python typos.py: did you mean ...? Repair typing mistakes in single words. Writes results.json.

The library: 20 novels. To get a fair test, each novel is the "new" text once: the dictionary comes from the other 19.
Typing mistakes are made up: one random mistake in a word (a letter is missing, one is too many, one is wrong, or two neighbours are swapped), so we know the truth.
The repair: if a word isn't in the dictionary, look at all dictionary words that are one mistake away, and take
  any      one of them by chance
  common   the one that is used most often
"""
import json
import random
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "q01_index"))
from books import BOOKS, text, words

ABC = "abcdefghijklmnopqrstuvwxyz"
mean = lambda v: sum(v) / len(v)


def near(w):
    """All strings that are one mistake away."""
    s = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    return ({a + b[1:] for a, b in s if b} | {a + b[1] + b[0] + b[2:] for a, b in s if len(b) > 1} | {a + c + b[1:] for a, b in s if b for c in ABC} | {a + c + b for a, b in s for c in ABC}) - {w}


def mistake(w, rng):
    while True:
        i, c = rng.randrange(len(w)), rng.choice(ABC)
        kind = rng.choice(("missing", "extra", "wrong", "swapped"))
        x = {"missing": w[:i] + w[i + 1:], "extra": w[:i] + c + w[i:], "wrong": w[:i] + c + w[i + 1:], "swapped": w[:i] + w[i + 1:i + 2] + w[i] + w[i + 2:]}[kind]
        if x != w:
            return x, kind


def repair(w, D, rng=None):
    """The word itself if we know it or find nothing near, otherwise the most common word near it (or any, with rng)."""
    if w in D:
        return w
    c = sorted(near(w) & D.keys())
    return w if not c else rng.choice(c) if rng else max(c, key=lambda x: D[x])


if __name__ == "__main__":
    by = {b: Counter() for b in BOOKS.values()}
    for i, b in BOOKS.items():
        plain = "".join(c for c in unicodedata.normalize("NFKD", text(i)) if not unicodedata.combining(c))       # é -> e, or a name with an accent falls apart
        by[b].update(x for x in words(plain) if len(x) >= 4)
    total = sum(by.values(), Counter())
    rng = random.Random(6)
    R = {"typos": [], "right words": []}
    for b in by:
        D = total - by[b]
        # A: 500 words from the running text of this book (common words come often), each with one mistake
        for w in rng.choices(list(by[b]), weights=by[b].values(), k=500):
            x, kind = mistake(w, rng)
            R["typos"].append({"book": b, "word": w, "typed": x, "kind": kind, "known": w in D, "real word": x in D, "near": len(near(x) & D.keys()), "any": repair(x, D, rng), "common": repair(x, D)})
        # B: 500 words from the same text, without a mistake
        for w in rng.choices(list(by[b]), weights=by[b].values(), k=500):
            R["right words"].append({"book": b, "word": w, "known": w in D, "common": repair(w, D), "uses": D[repair(w, D)]})
    A, B = R["typos"], R["right words"]
    out = {"words": len(total), "tests": len(A)}
    out["typos"] = {"real word": mean([r["real word"] for r in A]), "any": mean([r["any"] == r["word"] for r in A]), "common": mean([r["common"] == r["word"] for r in A]), "unchanged": mean([r["common"] == r["typed"] for r in A]), "wrong word": mean([r["common"] not in (r["typed"], r["word"]) for r in A])}
    for k in ("missing", "extra", "wrong", "swapped"):
        out["typos"][k] = mean([r["common"] == r["word"] for r in A if r["kind"] == k])
    out["by length"] = [[n, sum(len(r["word"]) == n for r in A), mean([r["common"] == r["word"] for r in A if len(r["word"]) == n]), mean([r["any"] == r["word"] for r in A if len(r["word"]) == n]), mean([r["near"] for r in A if len(r["word"]) == n])] for n in range(4, 13)]
    U = [r for r in B if not r["known"]]
    out["right words"] = {"unknown": len(U) / len(B), "changed": mean([r["common"] != r["word"] for r in B]), "changed of the unknown": mean([r["common"] != r["word"] for r in U])}
    print(json.dumps(out, indent=1))
    print("real words", Counter((r["word"], r["typed"]) for r in A if r["real word"]).most_common(25))
    print("wrong", [(r["word"], r["typed"], r["common"]) for r in A if r["common"] not in (r["typed"], r["word"])][:40])
    ch = Counter((r["book"], r["word"], r["common"]) for r in U if r["common"] != r["word"])
    print("harmed", ch.most_common(50))
    # the most common words of each novel that no other novel has: names, mostly
    out["names"] = {}
    for b in by:
        D = total - by[b]
        out["names"][b] = [[w, n, repair(w, D)] for w, n in by[b].most_common() if w not in D][:15]
        print(b, out["names"][b])
    N = [x for v in out["names"].values() for x in v]
    out["names changed"] = [sum(w != x for w, _, x in N), len(N)]
    # if one typed word in ten has a mistake (our assumption): how many of the changed words are right afterwards?
    t, h = out["typos"], out["right words"]["changed"]
    out["one in ten"] = {"good": .1 * t["common"], "wrong word": .1 * t["wrong word"], "was right before": .9 * h, "share good": .1 * t["common"] / (.1 * t["common"] + .1 * t["wrong word"] + .9 * h)}
    # only change a word if the new one is used at least k times
    out["careful"] = [[k, mean([r["common"] == r["word"] and total[r["word"]] - by[r["book"]][r["word"]] >= k for r in A]), mean([r["common"] != r["word"] and r["uses"] >= k for r in B])] for k in (1, 10, 100, 1000)]
    for w, x in (("whale", "whael"), ("whale", "whae")):
        out[x] = sorted(((c, total[c]) for c in near(x) & total.keys()), key=lambda c: -c[1])
    out["strings near whael"] = len(near("whael"))
    for k in ("names changed", "one in ten", "careful", "whael", "whae", "strings near whael"):
        print(k, out[k])
    json.dump(out, open("results.json", "w"))
