# Better together

Join a search by words with a search by meaning, then let a language model read the first 20 texts. (Find It: Search and Recommendations, episode 11, 2 January 2027.)

```
OPENBLAS_NUM_THREADS=4 python together.py   # lists and first20.json
python reader.py                            # Claude Haiku picks ten of 20 (needs the claude command; cost us about $0.27 per list)
OPENBLAS_NUM_THREADS=4 python together.py   # again, now with the reader
```

Texts: Cranfield, 1,400 texts, the 113 open questions. Joined by 1 / (60 + place) from each list. "Trained" is all-MiniLM-L6-v2, "meaning" is our own vectors from `../q09_meaning`.

| List | Good in the first ten | nDCG | First text good (of 113) |
|---|---|---|---|
| words (BM25) | 2.98 | 0.478 | 78 |
| meaning (our own) | 2.47 | 0.380 | 57 |
| trained | 3.29 | 0.499 | 71 |
| words + meaning | 2.92 | 0.455 | 71 |
| words + trained | 3.45 | 0.540 | 84 |
| all three | 3.29 | 0.512 | 78 |
| reader on words | 3.55 | 0.582 | 99 |
| reader on words + meaning | 3.54 | 0.579 | 94 |
| reader on words + trained | 3.96 | 0.621 | 93 |

| Step | Difference in the first ten | 95% range | Questions better / worse |
|---|---|---|---|
| words → words + meaning | −0.06 | −0.24 to +0.12 | 31 / 34 |
| words → trained | +0.31 | +0.04 to +0.58 | 46 / 28 |
| words → words + trained | +0.47 | +0.28 to +0.66 | 48 / 11 |
| trained → words + trained | +0.16 | −0.03 to +0.35 | |
| words + trained → all three | −0.16 | −0.33 to −0.01 | 19 / 28 |
| words + trained → reader | +0.51 | +0.35 to +0.70 | 46 / 8 |

Good texts in the first 20 of words + trained: 4.50. A perfect reader would get 4.44 into the first ten; with a perfect search, 7.1 are possible.

Limits: The collection is old and public, so both trained models may have seen it. The reader ran once per list. First we only planned the reader on words + meaning; the other two reader runs were added after we saw that result. The 60 (the usual value) and the 20 weren't tuned. The 112 locked questions weren't used.
