"""python books.py: gets 20 public-domain novels from Project Gutenberg (once, with a pause between them). pages() cuts them into pages of 250 words."""
import os
import re
import time
import urllib.request
from pathlib import Path

DATA = Path(os.environ.get("BOOKS", "/data/tmp/q01src/books"))
BOOKS = {2701: "Moby-Dick", 1342: "Pride and Prejudice", 84: "Frankenstein", 345: "Dracula", 1661: "The Adventures of Sherlock Holmes", 11: "Alice's Adventures in Wonderland", 98: "A Tale of Two Cities",
         1400: "Great Expectations", 174: "The Picture of Dorian Gray", 120: "Treasure Island", 35: "The Time Machine", 36: "The War of the Worlds", 1260: "Jane Eyre", 768: "Wuthering Heights", 2600: "War and Peace",
         2554: "Crime and Punishment", 76: "Adventures of Huckleberry Finn", 74: "The Adventures of Tom Sawyer", 164: "Twenty Thousand Leagues under the Sea", 103: "Around the World in Eighty Days"}


def text(i):
    """The book without the notes of Project Gutenberg at the start and the end."""
    s = (DATA / f"{i}.txt").read_text(encoding="utf-8-sig")
    return re.search(r"\*\*\* ?START OF.*?\*\*\*(.*?)\*\*\* ?END OF", s, re.S)[1]


def words(s):
    return re.findall(r"[a-z]+", s.lower().replace("’", "'").replace("'s", ""))


def pages(size=250):
    """A list of (book, page number, words)."""
    out = []
    for i, name in BOOKS.items():
        w = words(text(i))
        out += [(name, k // size + 1, w[k:k + size]) for k in range(0, len(w), size)]
    return out


if __name__ == "__main__":
    DATA.mkdir(parents=True, exist_ok=True)
    for i, name in BOOKS.items():
        if not (DATA / f"{i}.txt").exists():
            urllib.request.urlretrieve(f"https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt", DATA / f"{i}.txt")
            time.sleep(1)
        print(i, name, "|", re.search(r"Title: (.*)", (DATA / f"{i}.txt").read_text(encoding="utf-8-sig"))[1], len(words(text(i))))
