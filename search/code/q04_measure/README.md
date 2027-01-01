# Is it any good?

The same three searches, measured in five ways, and how many questions a comparison needs. (Find It: Search and Recommendations, episode 4, 1 January 2027.)

`python measure.py` (a few seconds; get the texts first with `../cranfield.py`) writes `results.json`. 1,400 texts, 113 open questions. The searches are from `../q03_length`.

| Measure | Length ignored | Points ÷ length | BM25 |
|---|---|---|---|
| share of good texts in the first ten (precision) | 0.254 | 0.233 | 0.298 |
| share of all good texts that are in the first ten (recall) | 0.346 | 0.327 | 0.404 |
| the first text is good | 0.522 (59 of 113) | 0.558 (63) | 0.690 (78) |
| 1 / place of the first good text (reciprocal rank) | 0.630 | 0.641 | 0.766 |
| points for the place, divided by the best list (nDCG) | 0.390 | 0.373 | 0.478 |

"Length ignored" against "÷ length": the winner changes with the measure, and every range of the difference contains zero. BM25 against both: ahead in all five, every range above zero.
A perfect search would have 7.1 good texts in the first ten on average, because 74 of the 113 questions have fewer than ten good texts.

With fewer questions (groups drawn 20,000 times from the 113, with repetition; good texts in the first ten):

| Questions | BM25 looks better / draw / "length ignored" looks better | "÷ length" looks better / draw / "length ignored" looks better |
|---|---|---|
| 1 | 39 / 53 / 8% | 29 / 35 / 36% |
| 5 | 80 / 12 / 8% | 30 / 13 / 57% |
| 20 | 98 / 1 / 1% | 21 / 5 / 74% |
| 113 | 100 / 0 / 0% | 4 / 1 / 95% |

Limits: every listed text counts as good, whatever its level (1 to 4 or −1, see `../q02_words`). A text that nobody judged counts as not good. The places give 1 / log2(place + 1), a usual choice, but only one of many.
