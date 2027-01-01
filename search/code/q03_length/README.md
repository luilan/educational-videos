# Long texts cheat

How much should the length of a text count? (Find It: Search and Recommendations, episode 3, 1 January 2027.)

`python length.py` (a few seconds; get the texts first with `../cranfield.py`) writes `results.json`. 1,400 texts, 113 open questions.

| | Good texts in the first ten (95% range) | First text is good (of 113) | Words in the first ten | With 100 giants: giants / good texts in the first ten |
|---|---|---|---|---|
| (1 + log times) × weight, as in episode 2 | 2.54 (2.19 to 2.89) | 59 | 266 | 9.6 / 0.28 |
| the same ÷ length | 2.33 (2.03 to 2.64) | 63 | 85 | 0.0 / 2.35 |
| BM25, k = 1.5, b = 0 (length doesn't count) | 2.54 (2.21 to 2.88) | 55 | 260 | 9.5 / 0.32 |
| BM25, k = 1.5, b = 0.75 | 2.98 (2.62 to 3.35) | 78 | 167 | 0.9 / 2.91 |
| BM25, k = 1.5, b = 1 | 2.99 (2.64 to 3.35) | 79 | 146 | 0.1 / 2.93 |
| BM25, k and b chosen on 4/5 of the questions, tested on the rest | 3.05 (2.69 to 3.42) | | | |

All texts have 161 words on average, the good texts 160. Differences on the same questions: episode 2 → BM25 (0.75) +0.44 (0.27 to 0.63; 44 better, 9 worse); episode 2 → ÷ length −0.21 (−0.46 to 0.04): not clear. So the whole gain of BM25 over episode 2 comes
from the length: with b = 0, it's the same as before.

Notes:

- A giant is ten texts, drawn by chance and glued together (1,560 words on average). Giants never count as good, although some contain a good text.
- The weight of a word is log(all texts / texts with the word), as in episode 2. The usual BM25 has a slightly different weight.
- k = 1.5 and b = 0.75 are usual values. In all five rounds, k = 1.5 and b = 0.9 were chosen. The whole grid is in `results.json`: from b = 0.5 on, it's nearly flat.
- These are short texts of similar length (most are abstracts). With books and tweets in one library, the length matters more.
