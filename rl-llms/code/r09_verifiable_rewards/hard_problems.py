"""Harder three-step word problems for episode 9 (two-digit multiplications), with a checker."""
import random
import re

NAMES = ["Tom", "Ana", "Lena", "Omar", "Mia", "Raj", "Sofia", "Ben", "Yuki", "Leo"]
TEMPLATES = [
    ("A store has {a} boxes of {b} pens. It sells {c} pens and then receives {d} boxes of {e} pens. How many pens does the store have?",
     lambda a, b, c, d, e: a * b - c + d * e),
    ("{n} buys {a} packs of {b} stickers, gives away {c} stickers, then buys {d} more packs of {e}. How many stickers does {n} have?",
     lambda a, b, c, d, e: a * b - c + d * e),
    ("A farm has {a} rows of {b} trees. {c} trees are cut down and {d} rows of {e} trees are planted. How many trees are there?",
     lambda a, b, c, d, e: a * b - c + d * e),
    ("A school orders {a} crates of {b} books, returns {c} books, and later orders {d} crates of {e} books. How many books does it keep?",
     lambda a, b, c, d, e: a * b - c + d * e),
]


def problems(n, seed):
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        t, f = rng.choice(TEMPLATES)
        a, b, c, d, e = rng.randint(23, 99), rng.randint(23, 99), rng.randint(20, 150), rng.randint(13, 49), rng.randint(13, 49)
        out.append((t.format(n=rng.choice(NAMES), a=a, b=b, c=c, d=d, e=e), f(a, b, c, d, e)))
    return out


def final_number(text):
    nums = re.findall(r"-?\d[\d,]*(?:\.\d+)?", text)
    if not nums:
        return None
    try:
        return float(nums[-1].replace(",", ""))
    except ValueError:
        return None


def correct(text, answer):
    v = final_number(text)
    return v is not None and abs(v - answer) < 1e-6
