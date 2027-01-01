"""Six kinds of cases. Each function takes a random generator and returns (data, truth). The truth is drawn by chance: in half of the worlds, the effect is zero.

  tea      400 people choose themselves if they drink a tea. Known: everybody's sleep score from before, tea, score after.
  course   400 people, a coin decides who gets a course. Some stop on the way, more often the weak ones. Everybody takes the test at the end.
  apps     20 learning apps, 100 people each, a coin decides inside each app's group. The best app is tested again with 400 new people.
  coach    2,000 shops. The 200 with the worst year: a coin decides which of them get a coach.
  towns    the blue town starts a free bus, the orange town doesn't. Shop visitors in 8 years before and 4 after. In half of the worlds, blue grows faster anyway.
  vitamin  400 people choose themselves if they take a vitamin. Known: vitamin and score after. Nothing from before.
"""
import numpy as np

KINDS = ("tea", "course", "apps", "coach", "towns", "vitamin")


def effect(g, lo=4, hi=8):
    return 0.0 if g.random() < 0.5 else float(g.uniform(lo, hi) * (1 if g.random() < 0.75 else -1))


def tea(g):
    e, pull = effect(g), g.uniform(0.5, 1.5)
    before = g.normal(60, 10, 400)
    t = g.random(400) < 1 / (1 + np.exp(-pull * (before - 60) / 10))
    return {"before": before, "tea": t, "after": 20 + 0.7 * before + e * t + g.normal(0, 7, 400)}, e


def course(g):
    e, pull = effect(g), g.uniform(0.5, 1.5)
    skill, c = g.normal(0, 1, 400), g.random(400) < 0.5
    stay = c & (g.random(400) < 1 / (1 + np.exp(-0.4 - pull * skill)))
    return {"course": c, "finished": stay, "test": 60 + 7 * skill + e * c + g.normal(0, 7, 400)}, e


def apps(g):
    real = np.zeros(20)
    if g.random() < 0.5:
        real[g.integers(20)] = g.uniform(4, 8)
    a, b = np.repeat(np.arange(20), 100), np.tile(np.arange(100) < 50, 20)
    y = 60 + real[a] * b + g.normal(0, 10, 2000)
    d = [y[(a == k) & b].mean() - y[(a == k) & ~b].mean() for k in range(20)]
    k = int(np.argmax(d))
    b2 = g.random(400) < 0.5
    return {"app": a, "used": b, "test": y, "best": k, "used again": b2, "test again": 60 + real[k] * b2 + g.normal(0, 10, 400)}, float(real[k])


def coach(g):
    e = effect(g)
    level = g.normal(100, 10, 2000)
    y1 = level + g.normal(0, 10, 2000)
    w = np.argsort(y1)[:200]
    c = g.random(200) < 0.5
    return {"year 1": y1[w], "coach": c, "year 2": level[w] + e * c + g.normal(0, 10, 200)}, e


def towns(g):
    e, drift, t = effect(g, 12, 20), 3.0 if g.random() < 0.5 else 0.0, np.arange(12)
    common = 6 * t + np.cumsum(g.normal(0, 8, 12))
    return {"year": t - 8, "blue": 200 + common + drift * t + e * (t >= 8) + g.normal(0, 4, 12), "orange": 140 + common + g.normal(0, 4, 12)}, e


def vitamin(g):
    d, e = tea(g)
    return {"vitamin": d["tea"], "after": d["after"]}, e


MAKE = dict(zip(KINDS, (tea, course, apps, coach, towns, vitamin)))
