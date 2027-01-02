# Side by side

Phrases: an index that also knows the place of each word. (Find It: Search and Recommendations, episode 7, 2 January 2027.)

`python phrases.py` (about 10 seconds; get the texts first with `../q01_index/books.py` and `../cranfield.py`) writes `results.json`.

20 novels, 10,964 pages of 250 words:

| Words | Pages with both | Side by side |
|---|---|---|
| white whale | 142 | 84 |
| red house | 86 | 0 |
| old man | 834 | 326 |
| sea captain | 255 | 9 |
| captain nemo | 238 | 237 |
| new york | 45 | 45 |

Memory (each number stored as the step from the last one, 7 bits in each byte, without the words themselves): page numbers 1.83 MB, places 3.47 MB more, together 2.9 times as much. 41,057 different words, 721,040 different pairs, 503,915 of them only once. A phrase that is cut by the end of a page is missed ("to be": 18 times, "white whale": never).

1,400 texts about flight, 113 open questions, BM25 plus points for pairs. The weight is chosen by cross-validation:

| | Good in the first ten | Against words alone (95% range) | Order (nDCG) |
|---|---|---|---|
| words alone | 2.98 | | 0.478 |
| + pairs side by side (weight 0.1 in all five rounds) | 3.03 | −0.02 to +0.11 | 0.485 (+0.000 to +0.014) |
| + pairs at most 5 words apart, any order | 2.96 | −0.10 to +0.04 | 0.475 |
| + pairs, weight 1 | 2.78 | | 0.441 |
| + pairs, weight 2 | 2.52 | | 0.402 |

Limits: the questions are whole sentences. In short searches for names, phrases should matter more, but we have no judgments for those. "Red house" was chosen because it has no hit at all. One kind of texts, one way to give points.
