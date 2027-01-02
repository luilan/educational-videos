"""python people.py: recommend films from what similar people liked, in a toy world where we know every taste. Writes results.json.

The toy world (made up): 500 films of 8 kinds, each with a quality between 0.5 and 1. Everybody has a favourite kind and a second kind.
Somebody likes a film with the chance quality x 0.9 (favourite kind), x 0.5 (second kind), x 0.1 (other kinds). The answer for every person and film is drawn once: that's the truth.
The kinds are not equally popular: 30% of the people have the most popular one as their favourite, 3% the rarest.
People have tried 5-80 films: famous ones more often, and their own kinds three times as often as others. The shop sees only who liked what; it never sees kinds, quality or fame.

The test: 1,000 new people who have tried m films each. Each gets ten films that they haven't tried. How many of the ten do they really like?
  chance    any ten films
  popular   the films with the most likes
  similar   the 50 people with the most similar likes vote, each vote weighted with the similarity (cosine); no similar people: popular
  knows     a shop that knows the kinds and the quality (the best that is possible without reading minds)
20 worlds; ranges: resampled worlds. The 50 was fixed before the first run.
"""
import json
from pathlib import Path

import numpy as np

KINDS, FILMS, NEW, WORLDS = 8, 500, 1000, 20
SHARE = np.array([.30, .20, .15, .11, .09, .07, .05, .03])
HISTORY = [0, 1, 2, 5, 10, 20, 50]


def people(rng, n):
    fav = rng.choice(KINDS, n, p=SHARE)
    second = (fav + rng.integers(1, KINDS, n)) % KINDS
    return fav, second


def world(rng, shop):
    """kind and quality of the films; taste, truth and the order in which films get tried, for the people of the shop and then the new ones"""
    kind, quality, fame = rng.integers(0, KINDS, FILMS), rng.uniform(.5, 1, FILMS), rng.lognormal(0, 1, FILMS)
    fav, second = people(rng, shop + NEW)
    base = np.where(kind == fav[:, None], .9, np.where(kind == second[:, None], .5, .1))
    chance = base * quality
    truth = rng.random(chance.shape) < chance
    weight = fame * np.where(base > .1, 3, 1)
    order = np.argsort(np.log(weight) + rng.gumbel(size=weight.shape), axis=1)[:, ::-1]   # drawn without repetition, by weight
    return kind, fav, chance, truth, order


def tried(order, counts):
    t = np.zeros(order.shape, bool)
    for i, c in enumerate(counts):
        t[i, order[i, :c]] = True
    return t


def similar(mine, likes, k=50):
    """points of every film for every person in mine, from the k people with the most similar likes"""
    a, b = mine.astype(np.float32), likes.astype(np.float32)
    s = a @ b.T / np.maximum(np.outer(np.sqrt(a.sum(1)), np.sqrt(b.sum(1))), 1)
    s += 1e-7 * np.random.default_rng(0).random(s.shape)          # ties by chance
    near = np.argpartition(-s, k, axis=1)[:, :k]
    w = np.take_along_axis(s, near, 1)
    w[w < 1e-5] = 0
    return np.einsum("ij,ijf->if", w, b[near]) + 1e-6 * b.sum(0), near


def ten(points, seen):
    return np.argsort(-np.where(seen, -np.inf, points), axis=1, kind="stable")[:, :10]


def good(best, truth):
    return np.take_along_axis(truth, best, 1).sum(1)


def span(v):
    v = np.array(v, float)
    r = np.random.default_rng(1).choice(v, (5000, len(v))).mean(1)
    return {"mean": float(v.mean()), "range": [float(np.percentile(r, 2.5)), float(np.percentile(r, 97.5))]}


def main():
    out = {}
    add = lambda k, v: out.setdefault(k, []).append(float(v))
    for w in range(WORLDS):
        rng = np.random.default_rng(w)
        shop = 3000
        kind, fav, chance, truth, order = world(rng, shop)
        seen = tried(order[:shop], rng.integers(5, 81, shop))
        likes = seen & truth[:shop]
        T, C, F, O = truth[shop:], chance[shop:], fav[shop:], order[shop:]
        rare, big = F == KINDS - 1, F == 0
        pop = np.broadcast_to(likes.sum(0) + .0, T.shape)
        for m in HISTORY:
            s = tried(O, [m] * NEW)
            sim, near = similar(s & T, likes)
            lists = {"chance": rng.random(T.shape), "popular": pop, "similar": sim, "knows": C}
            g = {k: good(ten(v, s), T) for k, v in lists.items()}
            for k in g:
                add(f"{k}, {m} tried", g[k].mean())
                if m in (0, 20):
                    add(f"{k}, {m} tried, rarest kind", g[k][rare].mean())
                    add(f"{k}, {m} tried, most popular kind", g[k][big].mean())
            add(f"similar - popular, {m} tried", (g["similar"] - g["popular"]).mean())
            if m == 20:
                add("same favourite among the 50", (fav[:shop][near] == F[:, None]).mean())
                add("same favourite by chance", (SHARE ** 2).sum())
                add("different films shown, popular", len(np.unique(ten(pop, s))))
                add("different films shown, similar", len(np.unique(ten(sim, s))))
                for k in (5, 10, 200, 1000):
                    add(f"similar, 20 tried, {k} people", good(ten(similar(s & T, likes, k)[0], s), T).mean())
                for n in (60, 100, 300, 1000):
                    add(f"similar, 20 tried, shop of {n}", good(ten(similar(s & T, likes[:n])[0], s), T).mean())
                    add(f"popular, 20 tried, shop of {n}", good(ten(np.broadcast_to(likes[:n].sum(0) + .0, T.shape), s), T).mean())
                # a new film: the 20 best films lose all their likes, and then get the likes of the first n people who try them
                best = np.argsort(-chance[:shop].mean(0))[:20]
                for n in (0, 10, 30, 100, 300):
                    L = likes.copy()
                    L[:, best] = False
                    for f in best:
                        who = rng.choice(shop, n, replace=False)
                        L[who, f] = truth[who, f]
                    b = ten(similar((s & T) & ~np.isin(np.arange(FILMS), best), L)[0], s | np.zeros_like(s))
                    add(f"new good films shown per 1,000 people, {n} tries", np.isin(b, best).sum())
                b = ten(sim, s)
                add("new good films shown per 1,000 people, old", np.isin(b, best).sum())
    res = {k: span(v) for k, v in out.items()}
    Path(__file__).with_name("results.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(f"{k:60s} {v['mean']:8.2f}  {v['range'][0]:.2f} to {v['range'][1]:.2f}")


if __name__ == "__main__":
    main()
