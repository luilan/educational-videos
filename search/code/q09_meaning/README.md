# Same meaning, other words

Word vectors from nothing but neighbours, and a search that uses them. (Find It: Search and Recommendations, episode 9, 2 January 2027.)

`python meaning.py` (about 20 seconds; needs numpy and scipy; get the texts first with `../q01_index/books.py` and `../cranfield.py`) writes `results.json`. Neighbours at most 5 places away, PPMI, pressed down to 100 numbers with SVD. All settings were fixed before we looked at a result, and not tuned afterwards.

Invented twins in 20 novels (on half of the pages, the word is replaced by a new one; 50 words in each row):

| The word comes | Twin is the nearest word | Twin is in the nearest ten |
|---|---|---|
| 20 to 49 times | 4 | 15 |
| 50 to 199 | 28 | 40 |
| 200 to 999 | 43 | 50 |
| 1,000 and more | 49 | 50 |

(The count is for the word before the swap, so word and twin each have about half of it.)

113 open questions, 1,400 texts about flight, vectors only from these texts:

| | Good in the first ten | Order (nDCG) | First text is good |
|---|---|---|---|
| words (BM25) | 2.98 | 0.478 | 0.690 |
| meaning | 2.47 | 0.380 | 0.504 |

Difference in the first ten: −0.76 to −0.27 (95% range), 19 questions better, 52 worse. In the first ten of both: 212 good texts, only words 125, only meaning 67, nobody 552.

73 of 956 pairs of question and good text share no word that is in less than 37% of the texts. First 100 places: words 0, meaning 13. First ten: 0 and 1.

Limits: 1,400 short texts are very little for word vectors. Modern models learn from far more text and read whole sentences, and they're much better. We didn't test one here (see episode 11 for putting both searches together). The missile example was chosen because it's the best pair without any shared word.
