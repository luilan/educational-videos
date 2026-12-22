"""Draw ten clocks and ten tangles into pictures/, and list them in puzzles.json: python puzzles.py"""
import json
import math
import random

from PIL import Image, ImageDraw, ImageFont

from pictures import INK, S, H, W, dot, line, new

rng = random.Random(11)
rows = []
font = ImageFont.load_default(34 * S)


def save(im, name, q, answer, kind):
    im.resize((W, H), Image.LANCZOS).save(f"pictures/{name}.png")
    rows.append({"name": name, "q": q, "answer": answer, "kind": kind})


for k in range(10):
    h, m = rng.randint(1, 12), rng.randint(0, 59)
    im, d = new()
    dot(d, 320, 240, 205, "white", w=7)
    for i in range(60):
        a = math.radians(6 * i - 90)
        r = 178 if i % 5 == 0 else 190
        line(d, [(320 + r * math.cos(a), 240 + r * math.sin(a)), (320 + 198 * math.cos(a), 240 + 198 * math.sin(a))], w=5 if i % 5 == 0 else 2)
    for i in range(1, 13):
        a = math.radians(30 * i - 90)
        d.text(((320 + 150 * math.cos(a)) * S, (240 + 150 * math.sin(a)) * S), str(i), font=font, fill=INK, anchor="mm")
    for deg, r, w in ((30 * (h % 12) + m / 2, 95, 13), (6 * m, 165, 7)):
        a = math.radians(deg - 90)
        line(d, [(320, 240), (320 + r * math.cos(a), 240 + r * math.sin(a))], w=w)
    dot(d, 320, 240, 11, INK)
    save(im, f"clock_{k}", "What time does this clock show? Write it as hours and minutes, like 4:25.", f"{h}:{m:02d}", "clock")

LEFT, RIGHT = "ABCD", "1234"
YS, KNOTS = [70, 175, 290, 400], [90, 205, 320, 435, 550]


def curve(heights):
    """A smooth line that goes through the given heights, as a list of (x, y)."""
    pts = []
    for x in range(90, 551, 2):
        k = min((x - 90) // 115, 3)
        t = (1 - math.cos(math.pi * (x - KNOTS[k]) / 115)) / 2
        pts.append((x, heights[k] * (1 - t) + heights[k + 1] * t))
    return pts


def clear(curves):
    """True if no two lines run along each other: wherever they are close, they must cross at a clear angle.

    Never three lines in one place.
    """
    for heights in zip(*[[p[1] for p in c] for c in curves]):
        h = sorted(heights)
        if h[2] - h[0] < 24 or h[3] - h[1] < 24:
            return False
    for i in range(4):
        for j in range(i):
            gap = [p[1] - q[1] for p, q in zip(curves[i], curves[j])]
            if any(abs(g) < 16 and abs(gap[n + 1] - gap[n - 1]) / 4 < 0.9 for n, g in list(enumerate(gap))[1:-1]):
                return False
    return True


for k in range(10):
    while True:
        perm = rng.sample(range(4), 4)
        curves = [curve([YS[i]] + [rng.uniform(40, 440) for _ in range(3)] + [YS[perm[i]]]) for i in range(4)]
        if clear(curves):
            break
    ys = YS
    im, d = new()
    for pts in curves:
        line(d, pts, w=4)
    for i in range(4):
        d.text((55 * S, ys[i] * S), LEFT[i], font=font, fill=INK, anchor="mm")
        d.text((588 * S, ys[i] * S), RIGHT[i], font=font, fill=INK, anchor="mm")
    start = rng.randrange(4)
    save(im, f"tangle_{k}", f"Follow the line that starts at {LEFT[start]}. Which number does it end at?", RIGHT[perm[start]], "tangle")
json.dump(rows, open("puzzles.json", "w"), indent=1)
