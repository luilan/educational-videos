# Did you mean…?

Repairing typing mistakes in single words, and what it does to words that were right. (Find It: Search and Recommendations, episode 6, 2 January 2027.)

`python typos.py` (a few seconds; get the novels first with `../q01_index/books.py`) writes `results.json`. Words with at least four letters. Each novel is the new text once, and the dictionary comes from the other 19. So "right answer" and dictionary never come from the same book.

10,000 words from the running text (500 per novel), each with one made-up mistake:

| | By chance | Most common near word |
|---|---|---|
| repaired | 61.8% | 84.1% |

With the most common word: 9.3% get a wrong word, 6.7% stay as typed (3.5% of all mistakes make another word that's in the dictionary). By kind: one letter too many 93.5%, swapped 88.9%, wrong letter 82.9%, missing letter 71.6%.

10,000 right words from the same texts: 3.7% aren't in the dictionary, 1.5% get changed. The 15 most common words that only one novel has (mostly names): 109 of 300 get changed.

If one word in ten has a mistake (an assumption, not a measurement): of 100 changed words, 79 are repaired, 9 had a mistake and get a wrong word, 12 were right before.

Change a word only if the new one comes at least k times:

| k | Mistakes repaired | Right words changed |
|---|---|---|
| 1 | 84.1% | 1.5% |
| 10 | 79.4% | 0.9% |
| 100 | 63.7% | 0.3% |
| 1,000 | 35.7% | 0.02% |

Limits: our mistakes are random. Real people hit neighbour keys, double letters, and write words as they sound. Only one mistake per word, and no look at the words around it. Accents are removed first (Rostóv → rostov).
