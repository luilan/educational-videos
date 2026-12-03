"""The arithmetic word-problem benchmark used throughout Evaluating LLMs, Hands-On: 200 problems written from templates
(seed 0), so we know every answer and no model can have seen them. Four kinds, 50 each: one step (+ or -), one step
(x), two steps, and one step with a distracting extra number.

    python make_bench.py      # → bench.json
"""
import json
import random

NAMES = ["Anna", "Ben", "Carla", "Dev", "Elif", "Farid", "Grace", "Hiro", "Ines", "Jonas", "Kemi", "Luca", "Maya", "Noor"]
THINGS = [("apples", "basket"), ("stamps", "album"), ("marbles", "jar"), ("books", "shelf"), ("coins", "box"),
          ("stickers", "folder"), ("pencils", "case"), ("shells", "bucket")]
PLURAL = {"basket": "baskets", "album": "albums", "jar": "jars", "shelf": "shelves", "box": "boxes", "folder": "folders",
          "case": "cases", "bucket": "buckets"}


def a_(word):
    return ("an " if word[0] in "aeiou" else "a ") + word


def one_step(r):
    n, (t, c) = r.choice(NAMES), r.choice(THINGS)
    a, b = r.randint(12, 89), r.randint(5, 60)
    if r.random() < 0.5:
        return f"{n} has {a} {t} in {a_(c)}. {n} gets {b} more {t}. How many {t} does {n} have now?", a + b
    a = a + b
    return f"{n} has {a} {t} in {a_(c)}. {n} gives away {b} {t}. How many {t} does {n} have now?", a - b


def times(r):
    n, (t, c) = r.choice(NAMES), r.choice(THINGS)
    a, b = r.randint(3, 12), r.randint(4, 15)
    return f"{n} fills {a} {PLURAL[c]} with {b} {t} each. How many {t} is that in total?", a * b


def two_steps(r):
    n, (t, c) = r.choice(NAMES), r.choice(THINGS)
    a, b, d = r.randint(20, 80), r.randint(5, 40), r.randint(3, 25)
    return (f"{n} has {a} {t}. {n} buys {b} more, then loses {d} of them. How many {t} does {n} have left?", a + b - d)


def distractor(r):
    n, m, (t, c) = r.choice(NAMES), r.choice(NAMES), r.choice(THINGS)
    a, b, x = r.randint(12, 89), r.randint(5, 60), r.randint(2, 30)
    return (f"{n} has {a} {t} and {x} friends. {m} gives {n} {b} {t}. How many {t} does {n} have now?", a + b)


def main():
    r = random.Random(0)
    items = []
    for kind, f in (("one step", one_step), ("times", times), ("two steps", two_steps), ("distractor", distractor)):
        seen = set()
        while sum(1 for i in items if i["kind"] == kind) < 50:
            q, a = f(r)
            if q not in seen:
                seen.add(q)
                items.append({"id": len(items), "kind": kind, "question": q, "answer": a})
    json.dump(items, open("bench.json", "w"), indent=1)
    print(len(items), items[0], items[60], items[110], items[160], sep="\n")


if __name__ == "__main__":
    main()
