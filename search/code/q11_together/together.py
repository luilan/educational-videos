"""python together.py: two searches in one list, and then a careful reader. Writes results.json. (python reader.py comes in between: see README.)

  words      BM25 (episode 3)
  meaning    our own vectors, learned only from these 1,400 texts (episode 9)
  trained    MiniLM, a small public model that has learned from very many sentence pairs
  a + b      both lists in one: a text gets 1 / (60 + place) from each list. Only the places count, not the points. This is the usual formula (reciprocal rank fusion), and we didn't tune it.
  reader: a  a language model reads the first 20 texts of list a, in a shuffled order, and picks the best ten
113 open questions, 1,400 texts.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).parent.parent / p) for p in ("", "q03_length", "q04_measure", "q05_endings", "q09_meaning")]
from cranfield import questions, texts, words
from endings import compare
from length import Library, ranges
from meaning import vectors
from measure import measures

mean = lambda v: sum(v) / len(v)
RAW = texts()
T = {n: words(w) for n, (_, w) in RAW.items()}
Q = [(n, words(q), g, q) for n, q, g in questions()]
IDS = sorted(T)
READ = ("words + meaning", "words + trained", "words")          # lists for the reader; the last two were added after we had seen the first result


def by_words():
    L = Library(T)
    out = []
    for _, q, _, _ in Q:
        r = L.rank(sorted(set(q)), "bm25", top=1400)
        out.append(r + [n for n in IDS if n not in set(r)])
    return out


def by_meaning():
    L = Library(T)
    V, X = vectors(list(T.values()))

    def vec(w):
        v = sum((L.idf.get(x, 0) * X[V[x]] for x in w if x in V), np.zeros(X.shape[1]))
        return v / max(np.linalg.norm(v), 1e-9)

    D = np.array([vec(T[n]) for n in IDS])
    return [[IDS[i] for i in np.argsort(-(D @ vec(sorted(set(q)))), kind="stable")] for _, q, _, _ in Q]


def by_trained():
    import torch
    from transformers import AutoModel, AutoTokenizer
    name = "sentence-transformers/all-MiniLM-L6-v2"
    tok, model = AutoTokenizer.from_pretrained(name), AutoModel.from_pretrained(name).eval()

    def vec(S):
        out = []
        with torch.no_grad():
            for i in range(0, len(S), 32):
                b = tok(S[i:i + 32], padding=True, truncation=True, max_length=256, return_tensors="pt")
                h, m = model(**b).last_hidden_state, b["attention_mask"][..., None]
                out.append(torch.nn.functional.normalize((h * m).sum(1) / m.sum(1), dim=1))
        return torch.cat(out).numpy()

    D, A = vec([RAW[n][1] for n in IDS]), vec([q for _, _, _, q in Q])
    return [[IDS[i] for i in np.argsort(-(D @ a), kind="stable")] for a in A]


def join(*lists, k=60):
    """one list per question: 1 / (k + place) from each list"""
    out = []
    for R in zip(*lists):
        s = {}
        for r in R:
            for p, n in enumerate(r, 1):
                s[n] = s.get(n, 0) + 1 / (k + p)
        out.append(sorted(s, key=lambda n: (-s[n], n)))
    return out


if __name__ == "__main__":
    R = {"words": by_words(), "meaning": by_meaning(), "trained": by_trained()}
    R["words + meaning"] = join(R["words"], R["meaning"])
    R["words + trained"] = join(R["words"], R["trained"])
    R["all three"] = join(R["words"], R["meaning"], R["trained"])
    json.dump({k: {str(n): r[:20] for (n, _, _, _), r in zip(Q, R[k])} for k in READ}, open("first20.json", "w"))
    if Path("reader.json").exists():
        A = json.loads(Path("reader.json").read_text())["answers"]
        for k in A:
            R[f"reader: {k}"] = [A[k][str(n)]["order"] + [x for x in r if x not in A[k][str(n)]["order"]] for (n, _, _, _), r in zip(Q, R[k])]
    M = {k: [measures(r[:10], g) for r, (_, _, g, _) in zip(v, Q)] for k, v in R.items()}
    out = {k: {m: {"mean": mean([x[m] for x in v]), "range": ranges([x[m] for x in v])} for m in ("ten", "order", "first")} for k, v in M.items()}
    for k, v in out.items():
        print(f"{k:26}", {m: round(x["mean"], 3) for m, x in v.items()})
    for a, b in (("words", "meaning"), ("words", "trained"), ("words", "words + meaning"), ("words", "words + trained"), ("trained", "words + trained"), ("words + trained", "all three"), ("words + meaning", "reader: words + meaning"), ("words", "reader: words + meaning"), ("words", "reader: words"), ("words + trained", "reader: words + trained"), ("words", "reader: words + trained"), ("reader: words", "reader: words + trained")):
        if b in M:
            out[f"{a} -> {b}"] = {m: compare([x[m] for x in M[a]], [x[m] for x in M[b]]) for m in ("ten", "order", "first")}
            print(a, "->", b, {m: {k: (v if isinstance(v, int) else tuple(round(y, 3) for y in v) if isinstance(v, tuple) else round(v, 3)) for k, v in c.items()} for m, c in out[f"{a} -> {b}"].items()})
    # good texts among the first 20, and what a perfect reader would make of them
    out["good in the first 20"] = {k: mean([len(set(r[:20]) & g) for r, (_, _, g, _) in zip(R[k], Q)]) for k in ("words", "meaning", "words + meaning", "words + trained")}
    out["perfect reader"] = {k: mean([min(10, len(set(r[:20]) & g)) for r, (_, _, g, _) in zip(R[k], Q)]) for k in READ}
    print(out["good in the first 20"], "perfect reader", out["perfect reader"])
    # an example for the formula: question 1 of the list, places of a text in both lists
    out["moves"] = []
    for (n, _, g, q), a, b, c in zip(Q, R["words"], R["meaning"], R["words + meaning"]):
        for x in g & set(c[:10]) - set(a[:10]):
            out["moves"].append([n, q, RAW[x][0], a.index(x) + 1, b.index(x) + 1, c.index(x) + 1])
    print(len(out["moves"]), out["moves"][:6])
    json.dump(out, open("results.json", "w"))
