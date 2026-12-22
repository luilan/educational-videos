"""python draw_clocks.py. Draws 100 clocks at random times into clocks/, half with numbers and half without, and writes clocks.json."""
import json
import math
import random

from PIL import Image, ImageDraw, ImageFont

S = 1200  # drawn large, saved at a third of the size
font = ImageFont.load_default(size=100)
rng = random.Random(14)


def point(angle, r):
    a = math.radians(angle)
    return S / 2 + r * math.sin(a), S / 2 - r * math.cos(a)


rows = []
times = rng.sample([(h, m) for h in range(1, 13) for m in range(60)], 100)
for i, (h, m) in enumerate(times):
    numbers = i % 2 == 0
    im = Image.new("RGB", (S, S), "white")
    d = ImageDraw.Draw(im)
    d.ellipse((50, 50, S - 50, S - 50), outline="black", width=16)
    for k in range(60):
        big = k % 5 == 0
        d.line((*point(6 * k, 535), *point(6 * k, 480 if big else 512)), fill="black", width=16 if big else 6)
    if numbers:
        for k in range(1, 13):
            d.text(point(30 * k, 400), str(k), font=font, fill="black", anchor="mm")
    d.line((*point(180 + 30 * h + m / 2, 60), *point(30 * h + m / 2, 270)), fill="black", width=34)
    d.line((*point(180 + 6 * m, 60), *point(6 * m, 460)), fill="black", width=16)
    d.ellipse((S / 2 - 30, S / 2 - 30, S / 2 + 30, S / 2 + 30), fill="black")
    name = f"clocks/{i:03d}.png"
    im.resize((400, 400), Image.LANCZOS).save(name)
    rows.append({"file": name, "time": f"{h}:{m:02d}", "numbers": numbers})
json.dump(rows, open("clocks.json", "w"), indent=1)
