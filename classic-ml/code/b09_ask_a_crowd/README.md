# Ask a crowd

A random forest from scratch. (Classic Machine Learning, episode 9, 30 December 2026.)

```
python forest.py            # the trial weeks only: here we chose the number of columns (about 2 minutes, 6 processes)
python forest.py --test     # also the test weeks; writes results.json
```

Data, plain table, trial weeks and test weeks as in episode 8 (`tree.py`). Each tree is as deep as possible. It learns from its own draw of the hours (as many as there are, with repeats, so it never sees
37% of them), and at each question it may choose only between a few columns, picked at random.

**Trial weeks**, 60 trees, wrong by how many bikes an hour:

| Columns at each question | One tree (average) | 60 trees |
|---|---|---|
| all 8 | 59 | 43.4 |
| **6** | 61 | **42.7** |
| 5 | 63 | 43.3 |
| 4 | 80 | 50.6 |
| 2 | 109 | 72.4 |

Few columns are bad here: often the hour is not among them, and nothing can replace it. Between 5, 6 and 8 columns there is no clear winner.

**Test weeks**, 200 trees:

| Method | Wrong by | 95% range | The forest is better by |
|---|---|---|---|
| **random forest, plain table** | **41.3** | 38 to 46 | |
| line, better columns made by hand (episode 3) | 47.7 | 43 to 53 | 6.3 (3.0 to 9.6) |
| one tree with 10 questions (episode 8) | 53.8 | 49 to 59 | 12.5 (8.9 to 16.1) |
| simple guess (episode 1) | 57.9 | 50 to 66 | 16.6 (10.7 to 22.6) |

| Trees | 1 | 2 | 3 | 5 | 10 | 20 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|---|---|
| wrong by (average of 20 choices) | 66 | 57 | 51 | 48 | 44 | 43 | 42 | 42 | 41 |

- Without the two random steps, all trees are the same, and five of them are as wrong as one (57.9).
- The mistakes of two trees of the forest have a correlation of 0.35. If it were 1, a crowd would not help at all.
- **Careful with the hours that a tree has never seen.** A known shortcut is to test the forest on them ("out-of-bag"). Here this gives an error of 25, much better than the 41 on later weeks: the hours just before and
  after are in the table, so it is the leak of episode 4.
- The average of the forest and the line with better columns is 42.5: no gain.

Limits: the largest guess is 883 bikes, the busiest test hour had 977, and the forest is too low by 10 bikes on average. It gets the real weather of the hour, not a forecast.
