"""The questions: products of two n-digit numbers and shopping lists to add up. Fixed seed, so anyone gets the same ones."""
import random

rng = random.Random(5)


def num(d):
    return rng.randint(10 ** (d - 1), 10 ** d - 1)


TIMES = [(d, a, b, a * b) for d in (2, 3, 4, 5, 6, 8, 10) for a, b in [(num(d), num(d)) for _ in range(20)]]
LISTS = []
for n in (10, 30, 60):
    for _ in range(10):
        cents = [rng.randint(45, 2999) for _ in range(n)]
        LISTS.append((n, [f"{c / 100:.2f}" for c in cents], f"{sum(cents) / 100:.2f}"))
JOBS = [{"kind": "times", "size": d, "q": f"What is {a} × {b}?", "answer": str(c)} for d, a, b, c in TIMES]
JOBS += [{"kind": "list", "size": n, "q": "Add up my shopping. What is the total in euros?\n" + "\n".join(ps), "answer": t} for n, ps, t in LISTS]
