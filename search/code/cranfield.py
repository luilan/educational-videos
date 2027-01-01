"""The Cranfield test collection (Cleverdon, 1960s): 1,400 short texts about flight, 225 questions, and for each question the texts that help, judged by people.

python cranfield.py fetches it once to $CRAN (default /data/tmp/q01src/cran) from the University of Glasgow. The texts are not in this repository.
Half of the questions (drawn by chance, seed 14) are locked until episode 14: questions() gives only the open ones.
"""
import io
import os
import random
import re
import tarfile
import urllib.request
from collections import defaultdict
from pathlib import Path

DATA = Path(os.environ.get("CRAN", "/data/tmp/q01src/cran"))
URL = "http://ir.dcs.gla.ac.uk/resources/test_collections/cran/cran.tar.gz"


def fetch():
    DATA.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(URL, timeout=60).read())) as t:
        for name in ("cran.all.1400", "cran.qry", "cranqrel"):
            (DATA / name).write_bytes(t.extractfile(name).read())


def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def parts(file):
    """(number, {letter: text}) of each record"""
    for r in re.split(r"^\.I ", (DATA / file).read_text(), flags=re.M)[1:]:
        head, *rest = re.split(r"^\.([TABW])\s*\n", r, flags=re.M)
        yield int(head), {k: " ".join(v.split()) for k, v in zip(rest[::2], rest[1::2])}


def texts():
    """number of the text -> (title, text). The text starts with its title."""
    return {n: (p.get("T", ""), p.get("W", "")) for n, p in parts("cran.all.1400")}


def questions(locked=False):
    """A list of (number, question, set of texts that help). The judgements count the questions 1, 2, 3, ..., in the order of the file."""
    good = defaultdict(set)
    for l in (DATA / "cranqrel").read_text().split("\n"):
        if l.strip():
            q, d, _ = re.findall(r"-?\d+", l)
            good[int(q)].add(int(d))
    Q = [(i, p["W"].rstrip(" ."), good[i]) for i, (_, p) in enumerate(parts("cran.qry"), 1)]
    random.Random(14).shuffle(Q)
    return sorted(Q[112:] if not locked else Q[:112])


if __name__ == "__main__":
    if not (DATA / "cranqrel").exists():
        fetch()
    T, Q = texts(), questions()
    print(len(T), "texts,", len(Q), "open questions,", sum(len(g) for _, _, g in Q) / len(Q), "helpful texts for each", sum(not w for _, w in T.values()), "empty")
