# Ask your neighbours

k nearest neighbours from scratch: find the most similar wines and average their grades. (Classic Machine Learning, episode 7, 30 December 2026.)

```
python neighbours.py        # needs only NumPy; writes results.json (about 15 seconds)
```

Data: Wine Quality (P. Cortez, A. Cerdeira, F. Almeida, T. Matos, J. Reis, UCI 186), CC BY 4.0. `../data.py` downloads it and removes 1,177 exact copies, so 5,320 of 6,497 rows stay.
Three random parts: 3,192 known wines, 1,064 to choose k, 1,064 for the test. The colour (red or white) isn't used.

| Method | Wrong by (grades, test wines) |
|---|---|
| always the average | 0.69 |
| neighbours, not scaled (k = 15) | 0.63 |
| neighbours, scaled, k = 1 | 0.64 |
| **neighbours, scaled, k = 15** | **0.55** |
| straight line (episode 2) | 0.55 |

Scaling helps by 0.08 (range 0.06 to 0.11). Neighbours against the line: 0.006 better, range -0.010 to 0.023, so there is no winner. Ten other random splits give the same picture
(raw 0.63 to 0.67, scaled 0.56 to 0.58, line 0.57 to 0.59).

**Why scale?** Without it, the two sulfur columns make up 99% of the squared distance, because their numbers are large. Alcohol makes up 0.04%.

**Useless columns** (random numbers, k chosen again each time):

| Extra columns | Nearest wine, as a share of a typical distance | Neighbours | Straight line |
|---|---|---|---|
| 0 | 23% | 0.55 | 0.55 |
| 11 | 49% | 0.59 | 0.56 |
| 100 | 79% | 0.63 | 0.56 |
| 500 | 90% | 0.65 | 0.61 |

**The copies.** If the 1,177 copies stay in the table, 24% of the test wines have an exact twin among the known wines. Then k = 1 has an error of 0.47 and looks like the best method. For the wines
without a twin, it is 0.61. This is a leak like in episode 4.

Limits: a few almost identical wines are still in the table. The grades are the opinions of a few tasters (the middle grade of at least three), and most of them are 5 or 6. The data has no names of the wines or makers.
