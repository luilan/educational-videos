# Learn from the mistakes

Gradient boosting from scratch. (Classic Machine Learning, episode 10, 31 December 2026.)

```
python boost.py            # the trial weeks only: 20 settings (about 5 minutes, 6 processes)
python boost.py --test     # also the test weeks; writes results.json
```

Data, plain table, trial weeks and test weeks as in episodes 8 and 9. Start with the average (181 bikes). Then grow a tree on the mistakes that are left (true number minus guess), add a part of its
answer (the step), and repeat. Each answer of a tree has at least 5 hours.

**Trial weeks:** the best error for each setting, and the number of trees where it is reached (at most 1,500):

| Questions in each tree | step 0.03 | step 0.1 | step 0.3 | step 1 |
|---|---|---|---|---|
| 2 | 76.6 (1,499) | 70.0 (1,082) | 67.8 (1,477) | 62.7 (517) |
| 4 | 45.6 (1,437) | 43.4 (1,077) | 42.1 (471) | 51.3 (64) |
| 6 | 41.2 (1,052) | 40.8 (680) | 42.1 (74) | 50.6 (4) |
| 8 | **38.6 (332)** | 39.3 (78) | 39.8 (40) | 46.5 (2) |
| 10 | 38.9 (264) | 39.4 (63) | 41.1 (34) | 47.9 (1) |

The forest of episode 9 has 42.7 on the same weeks.

**Test weeks**, with the best setting:

| Method | Wrong by | 95% range | Boosting is better by |
|---|---|---|---|
| random forest (episode 9) | **41.3** | 38 to 46 | -3.6 (-5.7 to -1.6) |
| boosting and forest, half each | 41.7 | 38 to 46 | -3.2 (-4.3 to -2.2) |
| **boosting** | 44.9 | 41 to 49 | |
| line, better columns made by hand (episode 3) | 47.7 | 43 to 53 | 2.7 (-1.1 to 6.4) |
| one tree with 10 questions (episode 8) | 53.8 | 49 to 59 | 8.9 (4.7 to 13.4) |
| simple guess (episode 1) | 57.9 | 50 to 66 | 13.0 (6.5 to 19.4) |

So boosting won on the trial weeks and lost on the test weeks. One possible reason is that we took the best of 20 settings with up to 1,500 numbers of trees each (for the forest, we compared 7). The best of
many tries is partly luck. We did not test this explanation, and the two periods also have different weather and a different number of rentals.

**Big and small steps** on the test weeks (depth 8):

| Trees | 1 | 2 | 10 | 50 | 100 | 200 | 500 | 1,500 |
|---|---|---|---|---|---|---|---|---|
| step 1, known hours | 39 | 33 | 23 | 13 | 8 | 3 | 0 | 0 |
| step 1, test | 60 | 56 | 61 | 67 | 70 | 70 | 71 | 71 |
| step 0.03, known hours | 132 | 129 | 105 | 47 | 26 | 19 | 15 | 10 |
| step 0.03, test | 194 | 189 | 156 | 78 | 50 | 43 | 46 | 47 |

Limits: one table and one autumn. Libraries for boosting have more tricks (random rows and columns for each tree, other penalties), which we don't use. The method is too low by 14 bikes on average, because, like every
tree method, it doesn't continue the growth. It gets the real weather, not a forecast.
