# Two lines go up

How often do two lines that have nothing to do with each other look related? (Why? Cause and Effect, episode 1, 31 December 2026.)

```
python lines.py        # needs only NumPy, a few seconds; writes results.json
```

**Pairs of chance.** A chance walk adds up random steps (normal distribution). Two walks, made independently. Share of pairs with a correlation stronger than 0.5 (plus or minus), from 20,000 pairs (5,000 for 1,000 steps):

| Steps | Noise (each point new) | Chance walks | Only the changes of the walks |
|---|---|---|---|
| 12 | 9.9% | 43% | 11.7% |
| 24 | 1.3% | 41% | 1.5% |
| 50 | under 0.1% | **40%** | under 0.1% |
| 100 | under 0.1% | 39% | under 0.1% |
| 1,000 | under 0.1% | **40%** | under 0.1% |

17% of the pairs with 50 steps are even stronger than 0.7. More steps don't help, because a walk never forgets its past: it is one long story, not many separate observations. The statistician Udny Yule described these
"nonsense-correlations between time-series" in 1926.

**The hunt.** Bikes rented in Washington, for each month of 2011. We make many chance walks, keep the one with the strongest correlation, and then look at 2012 (middle value of many repeated hunts):

| Walks to choose from | 2011, where we searched | 2012, new |
|---|---|---|
| 1 | 0.44 | 0.01 |
| 10 | 0.82 | 0.00 |
| 100 | 0.93 | 0.03 |
| 1,000 | **0.96** | **0.02** |

In single hunts, 2012 can still look good by luck: 7% of the lines found among 1,000 are over 0.7 there, too. So one new year isn't a perfect test.

**A real link for comparison:** the average temperature of the month and the bikes: 0.93 in 2011, 0.91 in 2012, 0.75 for the changes from month to month.

What was chosen: the twelve pairs in the video are the first twelve of their seed (7 of 12 are over 0.5, a little more than the average). The line in the hook is the strongest of these twelve. The hunt on screen is one single hunt
(0.93 in 2011, −0.59 in 2012), and the numbers after it come from 1,000 hunts.

Limits: with few points, the changes can fool you as well (11.7% with 12 steps). Comparing changes also hides slow, real effects. And a link that survives both checks is still no proof of a cause: that's what the next episodes are about.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0 (loaded by `classic-ml/code/data.py`).
