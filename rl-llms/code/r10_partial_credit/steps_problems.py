"""Episode 10: the hard word problems of episode 9, keeping their intermediate results so steps can be checked.

Every problem is  a*b - c + d*e : step 1 = a*b, step 2 = a*b - c, step 3 = d*e, final = the sum.
"""
import random
import re

NAMES = ["Tom", "Ana", "Lena", "Omar", "Mia", "Raj", "Sofia", "Ben", "Yuki", "Leo"]
TEMPLATES = [
    "A store has {a} boxes of {b} pens. It sells {c} pens and then receives {d} boxes of {e} pens. How many pens does the store have?",
    "{n} buys {a} packs of {b} stickers, gives away {c} stickers, then buys {d} more packs of {e}. How many stickers does {n} have?",
    "A farm has {a} rows of {b} trees. {c} trees are cut down and {d} rows of {e} trees are planted. How many trees are there?",
    "A school orders {a} crates of {b} books, returns {c} books, and later orders {d} crates of {e} books. How many books does it keep?",
]


def problems(n, seed):
    """Same generator and draws as episode 9's hard_problems.py, returning (question, answer, steps)."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        t = rng.choice(TEMPLATES)
        a, b, c, d, e = rng.randint(23, 99), rng.randint(23, 99), rng.randint(20, 150), rng.randint(13, 49), rng.randint(13, 49)
        out.append((t.format(n=rng.choice(NAMES), a=a, b=b, c=c, d=d, e=e), a * b - c + d * e,
                    {"step1": a * b, "step2": a * b - c, "step3": d * e}))
    return out


def numbers(text):
    vals = []
    for s in re.findall(r"-?\d[\d,]*", text):
        try:
            vals.append(int(s.replace(",", "")))
        except ValueError:
            pass
    return vals


def check(text, answer, steps):
    """Which steps appear correctly in the answer, and whether the final number is right."""
    nums = numbers(text)
    out = {k: v in nums for k, v in steps.items()}
    out["final"] = bool(nums) and nums[-1] == answer
    return out


def outcome_reward(c):
    return float(c["final"])


def process_reward(c):
    """Half for the final answer, one sixth for each correct intermediate result."""
    return 0.5 * c["final"] + (c["step1"] + c["step2"] + c["step3"]) / 6
