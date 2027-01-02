"""python endings.py: one word, many forms. Cut off the endings, so that "whale" and "whales" count as one word. Writes results.json.

  exact     every form is its own word (BM25 from episode 3)
  plural    only the s: wings -> wing, bodies -> body
  ours      also -ing, -ed, -ly, and an e at the end: heating, heated, heats -> heat; plate, plates -> plat
  first n   keep only the first n letters of each word
The rules were written before looking at any result. Questions and texts get the same treatment.
"""
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path[:0] = [str(Path(__file__).parent.parent / p) for p in ("", "q03_length", "q04_measure", "q01_index")]
from length import Library, Q, T, ranges
from measure import measures

VOWEL = set("aeiouy")
mean = lambda v: sum(v) / len(v)


def plural(w):
    if len(w) <= 3 or not w.isalpha():
        return w
    if w.endswith("ies"):
        return w[:-3] + "y" if len(w) > 4 else w[:-1]
    if w.endswith(("sses", "shes", "ches", "xes")):
        return w[:-2]
    if w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def ours(w):
    w = plural(w)
    if not w.isalpha():
        return w
    for end in ("ing", "ied", "ed", "ly"):
        rest = w[:-len(end)]
        if w.endswith(end) and len(rest) >= 3 and VOWEL & set(rest):
            w = rest + "y" if end == "ied" else rest
            if end in ("ing", "ed") and w[-1] == w[-2] and w[-1] not in "aeioulsz":
                w = w[:-1]                      # stopped -> stopp -> stop
            break
    return w[:-1] if len(w) > 3 and w.endswith("e") else w


WAYS = {"exact": lambda w: w, "plural": plural, "ours": ours} | {f"first {n}": (lambda w, n=n: w[:n]) for n in range(2, 11)}


def compare(a, b):
    d = [y - x for x, y in zip(a, b)]
    return {"mean": mean(d), "range": ranges(d), "better": sum(x > 1e-9 for x in d), "worse": sum(x < -1e-9 for x in d)}


if __name__ == "__main__":
    out, M, S, RANK = {}, {}, {}, {}
    for name, f in WAYS.items():
        L = Library({n: [f(x) for x in w] for n, w in T.items()})
        qs = [sorted({f(x) for x in q}) for _, q, _, _ in Q]
        RANK[name] = [L.rank(q, "bm25") for q in qs]
        M[name] = [measures(r, g) for r, (_, _, g, _) in zip(RANK[name], Q)]
        out[name] = {"words": len(L.at)} | {m: mean([x[m] for x in M[name]]) for m in ("ten", "order", "first")}
        if name != "exact":
            out[name] |= {"ten against exact": compare([x["ten"] for x in M["exact"]], [x["ten"] for x in M[name]]), "order against exact": compare([x["order"] for x in M["exact"]], [x["order"] for x in M[name]])}
        print(name, {k: v if isinstance(v, (int, dict)) else round(v, 3) for k, v in out[name].items()})
    out["plural -> ours"] = {m: compare([x[m] for x in M["plural"]], [x[m] for x in M["ours"]]) for m in ("ten", "order")}
    print("plural -> ours", out["plural -> ours"])
    # the questions that change the most, and the words that are merged in them
    forms = defaultdict(Counter)
    for w in T.values():
        for x in w:
            forms[ours(x)][x] += 1
    out["questions"] = []
    for i, (n, q, g, text) in enumerate(Q):
        d = round(10 * (M["ours"][i]["ten"] - M["exact"][i]["ten"]))
        out["questions"].append({"number": n, "text": text, "good": len(g), "exact": round(10 * M["exact"][i]["ten"]), "ours": round(10 * M["ours"][i]["ten"]), "change": d, "order": M["ours"][i]["order"] - M["exact"][i]["order"]})
    for r in sorted(out["questions"], key=lambda r: r["change"]):
        if abs(r["change"]) >= 2:
            print(r["change"], r["exact"], r["ours"], r["good"], r["number"], r["text"][:200])
            print("      ", {x: dict(forms[ours(x)]) for x in r["text"].split() if len(forms[ours(x)]) > 1})
    # one word at a time: merge the forms of only one word of the question, and see which one changes the result
    out["one word at a time"] = {}
    for n in (3, 209):
        i = next(i for i, r in enumerate(Q) if r[0] == n)
        g = Q[i][2]
        for x in sorted({ours(x) for x in Q[i][1]}):
            f = lambda w: ours(w) if ours(w) == x else "=" + w
            L = Library({k: [f(y) for y in w] for k, w in T.items()})
            r = L.rank(sorted({f(y) for y in Q[i][1]}), "bm25")
            k = len(set(r) & g)
            if k != round(10 * M["exact"][i]["ten"]):
                out["one word at a time"][f"{n} {x}"] = k
                print(n, "only", x, dict(forms[x]), round(10 * M["exact"][i]["ten"]), "->", k)
    # shorter questions: only the rarest words of each question (in the exact library)
    E = Library(T)
    print("words in a question", mean([len(q) for _, q, _, _ in Q]))
    out["short questions"] = {}
    for k in (1, 2, 3, 5):
        m = {}
        for name in ("exact", "ours"):
            f = WAYS[name]
            L = Library({n: [f(x) for x in w] for n, w in T.items()})
            m[name] = [measures(L.rank(sorted({f(x) for x in sorted((x for x in q if x in E.at), key=lambda x: (-E.idf[x], x))[:k]}), "bm25") + [-1] * 10, g) for _, q, g, _ in Q]
        out["short questions"][k] = {"exact": mean([x["ten"] for x in m["exact"]]), "ours": mean([x["ten"] for x in m["ours"]])} | {"ten": compare([x["ten"] for x in m["exact"]], [x["ten"] for x in m["ours"]]), "order": compare([x["order"] for x in m["exact"]], [x["order"] for x in m["ours"]])}
        print(k, out["short questions"][k])
    # the novels of episode 1: one word, all pages
    from books import pages
    at, f2 = defaultdict(set), defaultdict(Counter)
    for n, (_, _, w) in enumerate(pages()):
        for x in w:
            at[x].add(n)
            f2[ours(x)][x] += 1
    out["novels"] = {}
    for x in ("whale", "whales", "whaling", "evening", "even", "news", "new", "harpoon", "knife", "knives", "mouse", "mice", "run", "ran"):
        fs = sorted(f2[ours(x)], key=lambda y: -f2[ours(x)][y])
        out["novels"][x] = {"exact": len(at[x]), "merged": len(set().union(*(at[y] for y in fs))), "forms": {y: len(at[y]) for y in fs}}
        print(x, out["novels"][x])
    out["forms"] = {k: dict(v) for k, v in forms.items() if k in {ours(x) for x in ("heat", "flow", "wing", "bodies", "string", "using", "stress", "plate")}}
    print(out["forms"])
    json.dump(out, open("results.json", "w"))
