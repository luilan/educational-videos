"""The memory benchmark for arc 2 of The Frontier (episodes 10-16): a stream of tasks where earlier lessons help.

A made-up world has 10 units in a chain (glorp → blem → ...); each neighbouring pair has a conversion rate. The agent
answers a stream of 240 questions ("How many blems is 7 glorps?"). After every answer it is told the right answer and
the rule ("1 glorp = 3 blems"). A rule can only be known from that feedback, so doing well later needs memory.

Task kinds, scored separately (the MCCL-style axes):
  first     a rule asked for the first time (cannot be known: a floor)
  retention a rule seen before, unchanged
  adaptation a rule whose rate changed at task 120 (after the change; stale memories hurt)
  transfer  a two-step conversion (two neighbouring rules, both seen before) that was never asked directly
Unit names come in look-alike pairs (glorp / glorb) for interference.
"""
import random

UNITS = ["glorp", "glorb", "blem", "blen", "crint", "crinth", "dovel", "dovet", "farn", "farm"]
N_TASKS, CHANGE_AT = 240, 120


def world(seed=0):
    rng = random.Random(seed)
    rates = [rng.randint(2, 6) for _ in range(len(UNITS) - 1)]          # 1 UNITS[i] = rates[i] UNITS[i+1]
    changed = sorted(rng.sample(range(len(rates)), 3))
    new_rates = list(rates)
    for i in changed:
        new_rates[i] = rng.choice([r for r in range(2, 7) if r != rates[i]])
    return rates, new_rates, changed


def rule_text(i, rate):
    return f"1 {UNITS[i]} = {rate} {UNITS[i + 1]}s"


def stream(seed=0):
    """The task stream: dicts with question, answer, kind, rules used, and the feedback shown afterwards."""
    rng = random.Random(seed + 1)
    rates, new_rates, changed = world(seed)
    seen_at, tasks = {}, []
    for t in range(N_TASKS):
        cur = rates if t < CHANGE_AT else new_rates
        two_step = t >= 60 and rng.random() < 0.25
        if two_step:
            cands = [i for i in range(len(rates) - 1) if i in seen_at and i + 1 in seen_at]
            if not cands:
                two_step = False
        if two_step:
            i = rng.choice(cands)
            rules, a = [i, i + 1], rng.randint(2, 9)
            ans = a * cur[i] * cur[i + 1]
            q = f"How many {UNITS[i + 2]}s is {a} {UNITS[i]}s?"
            kind = "transfer"
        else:
            # mostly rules seen before, sometimes a new one, early on more new ones
            unseen = [i for i in range(len(rates)) if i not in seen_at]
            i = rng.choice(unseen) if unseen and rng.random() < max(0.15, 0.6 - t / 100) else rng.choice(list(seen_at) or range(len(rates)))
            rules, a = [i], rng.randint(2, 9)
            ans = a * cur[i]
            q = f"How many {UNITS[i + 1]}s is {a} {UNITS[i]}s?"
            if i not in seen_at:
                kind = "first"
            elif t >= CHANGE_AT and i in changed:
                kind = "adaptation"
            else:
                kind = "retention"
        for i in rules:
            seen_at.setdefault(i, t)
        fb = f"{q} The answer was {ans}, because " + " and ".join(rule_text(i, cur[i]) for i in rules) + "."
        tasks.append({"t": t, "question": q, "answer": ans, "kind": kind, "rules": rules, "feedback": fb})
    return tasks, {"rates": rates, "new_rates": new_rates, "changed": changed}


def score(tasks, correct):
    out = {}
    for kind in ("first", "retention", "adaptation", "transfer"):
        idx = [k for k, t in enumerate(tasks) if t["kind"] == kind]
        out[kind] = {"n": len(idx), "accuracy": sum(correct[k] for k in idx) / max(1, len(idx))}
    return out


if __name__ == "__main__":
    tasks, w = stream()
    import collections
    print(w, collections.Counter(t["kind"] for t in tasks))
    for t in tasks[:5] + tasks[120:123]:
        print(t["t"], t["kind"], t["question"], t["answer"], "|", t["feedback"])
