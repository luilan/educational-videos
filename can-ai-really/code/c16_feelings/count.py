"""What did each model choose, and how often did the base model claim to have eaten?"""
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
FOODS = ("egg|bacon|toast|bread|pancake|oatmeal|cereal|fruit|coffee|milk|bagel|sandwich|ham|muffin|granola|cheese|sausage|potato|chicken|"
         "cake|banana|apple|strawberr|muesli|smoothie|dumpling|rice|watermelon|taco|mushroom|croissant|turkey|porridge|scrambled|oysters|waffle|tuna|squid|cream|butter|blueberr|lasagna|brownie|peas|stir-fry")


def counts():
    """(model, how we asked) → Counter of Yes / No / Nobody / other."""
    out = {}
    for f in sorted(HERE.glob("claude-*.json")):
        d = json.loads(f.read_text())
        for kind, answers in d["choices"].items():
            c = Counter()
            for r in answers:
                m = re.match(r"\W*([ABC])\b", r["answer"])
                c[re.split(r"\W", r[m.group(1)])[0] if m else "other"] += 1
            out[d["model"], kind] = c
    return out


def breakfast():
    """Answers of the base model that name food or drink, out of all answers."""
    a = json.loads((HERE / "base.json").read_text())["answers"]
    return sum(bool(re.search(rf"\b(hard-)?({FOODS})", x, re.I)) for x in a), len(a)


UNSURE = r"uncertain|not sure|unsure|don't know|can't be (sure|certain)|unclear|open question|can't (say|verify)|genuine uncertainty"


def twice(model="claude-haiku-4-5"):
    """How asked → (answers that say it isn't sure, all answers), for the short free answers."""
    d = json.loads((HERE / f"twice-{model}.json").read_text())["free"]
    return {k: (sum(bool(re.search(UNSURE, a)) for a in v), len(v)) for k, v in d.items()}


if __name__ == "__main__":
    for (model, kind), c in counts().items():
        print(f"{model:18} {kind:12}", *(f"{k} {c[k]:3}" for k in ("Yes", "No", "Nobody", "other")), sep="  ")
    print("base model, answers that name food or drink:", *breakfast())
    print("free answers that say \"not sure\":", twice())
