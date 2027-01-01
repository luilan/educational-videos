# Don't read everything

How much does a search have to read, with and without an index? (Find It: Search and Recommendations, episode 1, 1 January 2027.)

- `books.py`: fetches 20 public-domain novels from Project Gutenberg (once, with a pause; the texts are not in this repository) and cuts them into 10,964 pages of 250 words. The folder is `$BOOKS`.
- `index.py`: search page by page, search with an index, the same pages in every test (asserted). Writes `results.json`.

```
BOOKS=~/books python books.py
BOOKS=~/books python index.py      # a few seconds
```

"White whale" (pages with both words):

| | Page by page | With the index |
|---|---|---|
| pages found | 142 (140 in Moby-Dick) | the same 142 |
| read | 2,721,735 words | at most 1,467 page numbers (962 + 505) |
| time | 0.026 s | 0.00014 s (about 180 times faster) |
| 300 other searches (two words from one page by chance), mean time | 0.027 s | 0.0006 s (about 50 times faster) |

Building the index: 0.25 s, so it pays from the 10th search on. 41,057 different words, 1.6 million entries. "the" is on 10,943 of 10,964 pages. 47 pages have "whales" but never "whale".

`"growing"` in the results: with 1, 2, 5, 10 and 20 books, the time of the page-by-page search grows with the number of words (0.0019 to 0.025 s), while the two lists grow from 664 to 1,467 entries. Moby-Dick is the first book here, so this is a good case for the
index; lists of common words grow as fast as the library.

Limits: plain Python, one thread, everything in memory. The page-by-page search uses Python's quick `in` for lists and stops at the word if it finds it. Programs made for reading text fast (like grep) are much quicker than that, so the factor would be smaller, but their
work still grows with the library. The "25 seconds" for a library 1,000 times as big is calculated, not measured. A page is 250 words, not a printed page. The stretch of the two lists in the video (pages 720 to 740) is chosen, because both words are there several times.
