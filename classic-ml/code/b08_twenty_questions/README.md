# Twenty questions

A decision tree from scratch. (Classic Machine Learning, episode 8, 30 December 2026.)

```
python tree.py            # the trial weeks only: here we chose the depth
python tree.py --test     # also the test weeks; writes results.json (about 40 seconds)
```

Data, trial weeks and test weeks as in episode 3. The tree gets the plain table of episode 2: temperature, humidity, wind, weather, workday, hour, month and day number, each as one number.
The depth is the largest number of questions for one hour.

**Trial weeks** (17 July to 10 September 2012), wrong by how many bikes an hour:

| Questions | Known hours | New weeks | Different answers |
|---|---|---|---|
| 1 | 97 | 142 | 2 |
| 5 | 64 | 93 | 32 |
| **10** | 28 | **47** | 819 |
| 15 | 10 | 53 | 5,763 |
| 20 | 2 | 57 | 10,794 |
| 30 | 0 | 57 | 12,647 |

**Test weeks** (11 September to 5 November 2012):

| Method | Wrong by | 95% range |
|---|---|---|
| tree, 10 questions | 53.8 | 49 to 59 |
| deepest tree | 57.9 | 53 to 63 |
| simple guess (episode 1) | 57.9 | 50 to 66 |
| line, the same plain table (episode 2) | 155.1 | 149 to 161 |
| line, better columns made by hand (episode 3) | **47.7** | 43 to 53 |

- The tree is better than the simple guess by 4.1, but the range is 0.03 to 9.0, so this is close.
- On the test weeks, 12 questions would have been a little better (51.0). We chose 10 before, so 53.8 is our result.
- The hour does 61% of the work (its share of the smaller squared error), the day number 18%, the workday 10%.
- **100 random columns:** with 10 questions, the error goes from 53.8 to 56.6, and 355 of the 797 questions in the tree are about random columns. With only 5 questions it doesn't change (96.7).
- A second way to stop: at least 20 hours in each answer. On the trial weeks it gives 46 at any depth from 13 on (we did not open the test for it).

Limits: a tree can't guess a number that is larger than its largest group average (here 800; the busiest test hour had 977). It doesn't continue the growth of the rental; on the test weeks
it is too low by 12 bikes on average. As before, it gets the real weather, not a forecast.
