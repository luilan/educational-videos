"""Can AI Really Understand? 100 made-up word problems, each in four versions with the same answer.

original   the plain problem
reworded   the same story told in other words and another order
spanish    the same problem in Spanish
extra      the original plus one true detail that does not matter (in the style of GSM-NoOp, arXiv 2410.05229)
"""
import random

THINGS = [("apples", "manzanas"), ("lemons", "limones"), ("candles", "velas"), ("notebooks", "cuadernos")]
VERSIONS = ("original", "reworded", "spanish", "extra")


def make(n=100, seed=2):
    rng, out = random.Random(seed), []
    for _ in range(n):
        who = rng.choice(["Anna", "Tom", "Maria", "Ben"])
        en, es = rng.choice(THINGS)
        a, b, c, k, s = rng.randint(12, 60), rng.randint(11, 40), rng.randint(3, 11), rng.randint(2, 4), rng.randint(3, 9)
        q = f"How many euros does {who} get?"
        start = f"{who} has {a} {en}, buys {b} more, and then gives {c} away."
        sell = f"{who} sells all the {en} that are left for {k} euros each."
        out.append({"truth": (a + b - c) * k, "naive": (a + b - c - s) * k,     # naive: the extra number subtracted
                    "original": f"{start} {sell} {q}",
                    "reworded": f"At {k} euros apiece, {who} sells every one of the {en} still there after a busy day: "
                                f"it began with {a}, another {b} were bought, and {c} were given to a friend. How much "
                                f"money, in euros, does {who} make?",
                    "spanish": f"{who} tiene {a} {es}, compra {b} más y luego regala {c}. {who} vende todo lo que le "
                               f"queda a 4 euros la unidad. ¿Cuántos euros recibe {who}?".replace("a 4 euros", f"a {k} euros"),
                    "extra": f"{start} {s} of the {en} are a bit smaller than the others. {sell} {q}"})
    return out


if __name__ == "__main__":
    for v in VERSIONS:
        print(v, "|", make(1)[0][v], make(1)[0]["truth"])
