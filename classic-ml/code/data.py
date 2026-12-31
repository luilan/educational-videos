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


def bank():
    """All customers as a list of dicts, in order of the calls (May 2008 to November 2010). `yes` is the answer. `seconds` is the length of the last call.

    Bank Marketing (Moro, Rita, Cortez, 2014), UCI Machine Learning Repository 222, CC BY 4.0, file bank-full.csv.
    """
    f = HERE / "bank.zip"
    if not f.exists():
        HERE.mkdir(exist_ok=True)
        urllib.request.urlretrieve("https://archive.ics.uci.edu/static/public/222/bank+marketing.zip", f)
    inner = zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(f).read("bank.zip")))
    rows = []
    for r in csv.DictReader(io.StringIO(inner.read("bank-full.csv").decode()), delimiter=";"):
        rows.append({"age": int(r["age"]), "job": r["job"], "marital": r["marital"], "education": r["education"], "default": r["default"] == "yes", "balance": int(r["balance"]),
                     "housing": r["housing"] == "yes", "loan": r["loan"] == "yes", "contact": r["contact"], "day": int(r["day"]), "month": r["month"], "calls": int(r["campaign"]),
                     "days since": int(r["pdays"]), "earlier calls": int(r["previous"]), "earlier result": r["poutcome"], "seconds": int(r["duration"]), "yes": r["y"] == "yes"})
    return rows


WINE = ("fixed acidity", "volatile acidity", "citric acid", "residual sugar", "chlorides", "free sulfur dioxide", "total sulfur dioxide", "density", "pH", "sulphates", "alcohol")


def wine(repeats=False):
    """All wines as a list of dicts: 11 measurements, `grade` (the answer, from tasters) and `red`. Many rows are exact copies: only the first one is kept.

    Wine Quality (Cortez, Cerdeira, Almeida, Matos, Reis, 2009), UCI Machine Learning Repository 186, CC BY 4.0.
    """
    f = HERE / "wine.zip"
    if not f.exists():
        HERE.mkdir(exist_ok=True)
        urllib.request.urlretrieve("https://archive.ics.uci.edu/static/public/186/wine+quality.zip", f)
    rows, seen = [], set()
    for color in ("red", "white"):
        for r in csv.DictReader(io.StringIO(zipfile.ZipFile(f).read(f"winequality-{color}.csv").decode()), delimiter=";"):
            key = (color, *r.values())
            if key in seen and not repeats:
                continue
            seen.add(key)
            rows.append({**{k: float(r[k]) for k in WINE}, "grade": int(r["quality"]), "red": color == "red"})
    return rows


PENGUIN = ("bill length", "bill depth", "flipper length", "body mass")


def penguins():
    """The penguins with all four measurements (342 of 344), as a list of dicts. `species` is only for checking: the method doesn't see it.

    Palmer Penguins (Horst, Hill, Gorman, 2020), data collected by Kristen Gorman and the Palmer Station LTER, CC0.
    """
    f = HERE / "penguins.csv"
    if not f.exists():
        HERE.mkdir(exist_ok=True)
        urllib.request.urlretrieve("https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv", f)
    old = ("bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g")
    return [{**{n: float(r[o]) for n, o in zip(PENGUIN, old)}, "species": r["species"], "island": r["island"], "sex": r["sex"]}
            for r in csv.DictReader(open(f)) if all(r[o] != "NA" for o in old)]
