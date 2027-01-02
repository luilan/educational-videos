# One word, many forms

What happens if "whale", "whales" and "whaling" count as one word? (Find It: Search and Recommendations, episode 5, 2 January 2027.)

`python endings.py` (under a minute; get the texts first with `../cranfield.py` and `../q01_index/books.py`) writes `results.json`. The search is BM25 from `../q03_length`. The rules in `ours()` were written before we looked at any result.

1,400 texts about flight, 113 open questions, good texts in the first ten:

| Words | Different words | Good | Against exact (95% range) | Better / worse | Order (nDCG) |
|---|---|---|---|---|---|
| exact | 7,467 | 2.98 | | | 0.478 |
| only the -s | 6,506 | 3.10 | +0.01 to +0.23 | 23 / 12 | 0.491 |
| our rules | 5,398 | 3.08 | −0.03 to +0.21 | 27 / 16 | 0.490 |
| first 6 letters | 5,116 | 3.10 | −0.02 to +0.25 | 24 / 16 | 0.499 |
| first 3 letters | 1,736 | 2.55 | −0.67 to −0.20 | 17 / 43 | 0.398 |

Only the rarest words of each question (rarest in the exact library), exact → our rules:

| Words kept | Exact | Our rules | Range | Better / worse |
|---|---|---|---|---|
| 1 | 0.88 | 1.08 | +0.08 to +0.33 | 13 / 2 |
| 2 | 1.53 | 1.65 | +0.02 to +0.23 | 16 / 6 |
| 3 | 1.80 | 1.82 | −0.10 to +0.15 | 16 / 16 |
| 5 | 2.27 | 2.33 | −0.07 to +0.18 | 20 / 15 |

20 novels, pages: "whales" 182 → 577 with all forms. False friends: "evening" (766) joins "even" (2,043), "news" (330) joins "new" (1,034). Missed: knife/knives, mouse/mice, run/ran.

Joining the forms of a single word: "slabs" (6 texts) with "slab" (11) brings question 3 from 5 to 7 good texts, "flows" (136) with "flow" (701) brings question 209 from 3 to 2. These are the two questions with the biggest changes, chosen for that.

Limits: nine lengths and four question sizes were tried, and with so many tries one can look good by chance. The ranges don't correct for that. Our rules are simpler than known stemmers (for example Porter's), which we didn't test. English only.
