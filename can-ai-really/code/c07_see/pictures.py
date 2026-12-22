"""Draw every picture for the test into pictures/, and list the questions in pictures.json: python pictures.py

Ten familiar things, each drawn twice: the usual way, and with one extra part. Plus ten pictures of scattered apples to count.
"""
import json
import math
import os
import random

from PIL import Image, ImageDraw

S = 3  # draw large, then shrink, for smooth edges
INK, W, H = (40, 40, 50), 640, 480
os.makedirs("pictures", exist_ok=True)


def new():
    im = Image.new("RGB", (W * S, H * S), "white")
    return im, ImageDraw.Draw(im)


def s(*v):
    return [x * S for x in v]


def dot(d, x, y, r, fill, outline=INK, w=3):
    d.ellipse(s(x - r, y - r, x + r, y + r), fill=fill, outline=outline, width=w * S)


def line(d, pts, fill=INK, w=5):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")


def poly(d, pts, fill, w=4):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    line(d, list(pts) + [pts[0], pts[1]], w=w)


def ring(cx, cy, r, n, start=-90):
    return [(cx + r * math.cos(math.radians(start + 360 * k / n)), cy + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]


def dog(d, n):
    xs = [215 + 200 * k / (n - 1) for k in range(n)]
    for x in xs:
        d.rounded_rectangle(s(x - 11, 270, x + 11, 400), 9 * S, fill=(176, 120, 70), outline=INK, width=3 * S)
    line(d, [(205, 220), (160, 165)], w=9)
    d.rounded_rectangle(s(190, 195, 440, 300), 45 * S, fill=(196, 140, 86), outline=INK, width=3 * S)
    dot(d, 465, 175, 48, (196, 140, 86))
    d.ellipse(s(490, 172, 545, 208), fill=(214, 165, 115), outline=INK, width=3 * S)
    dot(d, 540, 182, 7, INK)
    dot(d, 477, 162, 5, INK)
    d.ellipse(s(422, 135, 452, 205), fill=(120, 78, 44), outline=INK, width=3 * S)


def spider(d, n):
    k = n // 2
    for side in (-1, 1):
        for i in range(k):
            y = 170 + 130 * i / (k - 1)
            line(d, [(320 + side * 40, 210 + 50 * i / (k - 1)), (320 + side * 130, y - 45), (320 + side * 190, y + 55)], w=6)
    dot(d, 320, 265, 68, (90, 80, 100))
    dot(d, 320, 180, 36, (120, 108, 132))
    dot(d, 308, 170, 5, "white", w=1)
    dot(d, 332, 170, 5, "white", w=1)


def star(d, n):
    out, inn = ring(320, 245, 185, n), ring(320, 245, 80, n, -90 + 180 / n)
    poly(d, [p for pair in zip(out, inn) for p in pair], (245, 150, 90))
    dot(d, 303, 235, 6, INK)
    dot(d, 337, 235, 6, INK)


def clover(d, n):
    line(d, [(320, 230), (335, 440)], fill=(60, 130, 60), w=9)
    for x, y in ring(320, 210, 82, n):
        dot(d, x, y, 54 if n < 5 else 46, (90, 175, 90))
    dot(d, 320, 210, 16, (70, 150, 70), w=1)


def stop(d, n):
    line(d, [(320, 300), (320, 470)], fill=(130, 130, 130), w=14)
    poly(d, ring(320, 210, 165, n, -90 + 180 / n), (205, 45, 45), w=5)
    from PIL import ImageFont
    f = ImageFont.load_default(82 * S)
    d.text((320 * S, 210 * S), "STOP", font=f, fill="white", anchor="mm")


def lights(d, n):
    h = 100 * n + 20
    d.rounded_rectangle(s(255, 240 - h / 2, 385, 240 + h / 2), 22 * S, fill=(60, 60, 66), outline=INK, width=4 * S)
    for k, c in enumerate([(225, 60, 50), (240, 185, 50), (70, 180, 90), (70, 130, 220)][:n]):
        dot(d, 320, 240 - h / 2 + 60 + 100 * k, 40, c)


def guitar(d, n):
    dot(d, 180, 240, 130, (205, 145, 80))
    dot(d, 320, 240, 95, (205, 145, 80))
    d.rectangle(s(180, 160, 330, 320), fill=(205, 145, 80))
    dot(d, 270, 240, 45, (60, 40, 30))
    d.rectangle(s(330, 205, 600, 275), fill=(110, 70, 45), outline=INK, width=3 * S)
    d.rectangle(s(125, 195, 145, 285), fill=(70, 45, 30))
    for k in range(n):
        y = 213 + 54 * k / (n - 1)
        line(d, [(135, y), (600, y)], fill=(250, 245, 225), w=2)


def hand(d, n):
    skin = (240, 195, 160)
    k = n - 1
    for i in range(k):
        x = 235 + 170 * i / (k - 1)
        top = 90 + 30 * abs(i - (k - 1) / 2)
        d.rounded_rectangle(s(x - 15, top, x + 15, 290), 15 * S, fill=skin, outline=INK, width=3 * S)
    line(d, [(415, 350), (500, 265)], w=38)
    line(d, [(410, 355), (498, 267)], fill=skin, w=32)
    dot(d, 500, 265, 19, skin)
    line(d, [(405, 360), (496, 269)], fill=skin, w=30)
    d.rounded_rectangle(s(215, 240, 425, 430), 45 * S, fill=skin, outline=INK, width=3 * S)
    line(d, [(400, 365), (440, 325)], fill=skin, w=26)


def snowflake(d, n):
    for x, y in ring(320, 240, 190, n):
        line(d, [(320, 240), (x, y)], fill=(70, 130, 200), w=9)
        ax, ay = x - 320, y - 240
        for f in (0.55, 0.8):
            for a in (45, -45):
                c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
                bx, by = 320 + ax * f, 240 + ay * f
                line(d, [(bx, by), (bx + (ax * c - ay * q) * 0.2, by + (ax * q + ay * c) * 0.2)], fill=(70, 130, 200), w=6)


def butterfly(d, n):
    pairs = n // 2
    for side in (-1, 1):
        for i in range(pairs):
            y = 240 + (i - (pairs - 1) / 2) * (300 / pairs)
            rx, ry = 95, 135 / pairs
            d.ellipse(s(320 + side * 105 - rx, y - ry, 320 + side * 105 + rx, y + ry), fill=[(240, 150, 60), (245, 190, 80), (230, 110, 80)][i], outline=INK, width=3 * S)
    d.rounded_rectangle(s(308, 100, 332, 390), 12 * S, fill=INK)
    line(d, [(318, 105), (285, 50)], w=4)
    line(d, [(322, 105), (355, 50)], w=4)


THINGS = [("dog", dog, 4, 5, "How many legs does this dog have?"), ("spider", spider, 8, 10, "How many legs does this spider have?"),
          ("starfish", star, 5, 6, "How many arms does this starfish have?"), ("clover", clover, 3, 5, "How many leaves does this clover have?"),
          ("stop", stop, 8, 9, "How many sides does this stop sign have?"), ("lights", lights, 3, 4, "How many lights does this traffic light have?"),
          ("guitar", guitar, 6, 7, "How many strings does this guitar have?"), ("hand", hand, 5, 6, "How many fingers does this hand have, counting the thumb?"),
          ("snowflake", snowflake, 6, 7, "How many arms does this snowflake have?"), ("butterfly", butterfly, 4, 6, "How many wings does this butterfly have?")]
rows = []


def save(im, name, q, n, kind, usual=None):
    im.resize((W, H), Image.LANCZOS).save(f"pictures/{name}.png")
    rows.append({"name": name, "q": q, "answer": n, "kind": kind, "usual": usual})


if __name__ == "__main__":
    for name, fn, usual, odd, q in THINGS:
        for kind, n in (("usual", usual), ("odd", odd)):
            im, d = new()
            fn(d, n)
            save(im, f"{name}_{kind}", q, n, kind, usual)

    rng = random.Random(7)
    for n in (4, 6, 8, 11, 14, 17, 23, 29, 37, 46):
        im, d = new()
        pts = []
        while len(pts) < n:
            p = (rng.uniform(30, W - 30), rng.uniform(40, H - 30))
            if all(math.dist(p, q) > 46 for q in pts):
                pts.append(p)
        for x, y in pts:
            line(d, [(x, y - 14), (x + 5, y - 27)], fill=(110, 70, 40), w=4)
            dot(d, x, y, 18, (210, 60, 55), w=2)
        save(im, f"apples_{n}", "How many apples are in this picture?", n, "count")
    json.dump(rows, open("pictures.json", "w"), indent=1)
