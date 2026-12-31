# How many people?

A real effect can hide in noise. And the small studies that find it exaggerate it. (Why? Cause and Effect, episode 5, 31 December 2026.)

```
python many.py        # needs only NumPy, about 13 seconds; writes results.json
```

The made-up school of episode 4: a coin decides who gets the learning app, and the app brings exactly 3 points. The scores have a spread of 10.4 points. Each row comes from 4,000 studies.

A study "finds something" if chance alone makes such a big difference in fewer than 5 of 100 studies (t test, two sides).

| Pupils | Studies that find the 3 points | Average report of these studies |
|---|---|---|
| 20 | 9% | 10.0 |
| 40 | **14%** | **7.7** |
| 100 | 31% | 5.4 |
| 200 | 52% | 4.1 |
| 400 | **82%** | **3.3** |
| 800 | 99% | 3.0 |
| 1,600 | 100% | 3.0 |

- The average of *all* studies is right for every size (2.9 to 3.1). Only the selection of the finds makes it wrong. This is called the winner's curse.
- With 40 pupils, no study with a difference under 4.3 points passes. So a study that small can't report the truth and be a find at the same time.
- With 20 pupils, 5% of the finds even have the wrong sign: they say that the app is harmful. With 40 pupils, it's 2%.
- If the app brings nothing, about 5% of the studies find something, for every size. That's how the limit is defined.

**Half the effect needs four times the pupils**

| Effect | Pupils | Studies that find it |
|---|---|---|
| 3 points | 400 | 82% |
| 1.5 points | 400 | 31% |
| 1.5 points | 1,600 | 81% |

Rule of thumb for about 80%, all pupils together: 32 × spread² / effect². For our school: 387 pupils for 3 points, 1,548 for 1.5 points.

**Less noise.** Last year's score (taken before the coin) as one more column, as in episode 2:

| Pupils | Without | With last year's score |
|---|---|---|
| 100 | 31% | 60% |
| 200 | 52% | **88%** |
| 400 | 82% | 99% |

This works so well because last year's score contains the same drive in our school. In real life, the gain depends on how well the earlier score predicts the new one. The column has to come from *before* the coin.

The twenty studies on screen are the first ones of seed 55, for 40 pupils and then for 400 pupils (2 and 15 finds).
