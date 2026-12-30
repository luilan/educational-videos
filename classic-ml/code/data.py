"""The public tables of this series. They are downloaded once into code/data/ (not part of the repo).

Bikes: Bike Sharing (Fanaee-T, 2013), UCI Machine Learning Repository 275, CC BY 4.0. One row for each hour of a bike rental in Washington, 2011-2012.
"""
import csv
import io
import urllib.request
import zipfile
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).parent / "data"
LAST = date(2012, 12, 31)
SEALED = LAST - timedelta(days=8 * 7 - 1)      # the last eight weeks: nobody looks at them before episode 14
TEST = SEALED - timedelta(days=8 * 7)          # the eight weeks before: the test weeks of the scoreboard


def bikes(sealed=False):
    """All hours as a list of dicts, in order. The columns `casual` and `registered` are removed: together they ARE the answer."""
    f = HERE / "bikes.zip"
    if not f.exists():
        HERE.mkdir(exist_ok=True)
        urllib.request.urlretrieve("https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip", f)
    rows = []
    for r in csv.DictReader(io.StringIO(zipfile.ZipFile(f).read("hour.csv").decode())):
        d = date.fromisoformat(r["dteday"])
        if d >= SEALED and not sealed:
            continue
        rows.append({"day": d, "hour": int(r["hr"]), "workday": int(r["workingday"]), "holiday": int(r["holiday"]), "weekday": int(r["weekday"]), "month": int(r["mnth"]),
                     "season": int(r["season"]), "weather": int(r["weathersit"]), "temp": float(r["temp"]), "feels": float(r["atemp"]), "humidity": float(r["hum"]),
                     "wind": float(r["windspeed"]), "bikes": int(r["cnt"])})
    return rows


def split(rows):
    """Past and test weeks. Never at random: a forecast can't know the future."""
    return [r for r in rows if r["day"] < TEST], [r for r in rows if TEST <= r["day"] < SEALED]
