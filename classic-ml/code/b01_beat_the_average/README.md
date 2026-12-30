# Beat the average

How good are simple guesses, before we use any learning method? (Classic Machine Learning, episode 1, 30 December 2026.)

Data: Bike Sharing (H. Fanaee-T, 2013), UCI Machine Learning Repository 275, CC BY 4.0. `../data.py` downloads it once and removes the columns `casual` and
`registered` (together they are the answer).

```
python baselines.py        # needs only NumPy, runs in a second, writes results.json
```

- **Past:** 1 January 2011 to 10 September 2012 (14,731 hours). Every guess is made from these.
- **Test:** 11 September to 5 November 2012 (1,308 hours, 288 bikes an hour on average).
- **Closed:** the last eight weeks of 2012. No episode looks at them before the finale.

| Guess | Wrong by (bikes an hour) | 95% range | On average too low by |
|---|---|---|---|
| the average of the past (181) | 199.5 | 190 to 209 | 107.5 |
| average for the hour | 131.5 | 122 to 141 | 108.0 |
| average for the hour and kind of day (workday or not) | 118.3 | 109 to 128 | 108.1 |
| the same, but only from the last 8 weeks of the past | **57.9** | 50 to 66 | 3.1 |
| the same hour, one week ago | 61.9 | 52 to 73 | -9.7 |

Notes:

- "Wrong by" is the mean absolute error. The ranges come from drawing the 56 test days again 2,000 times (whole days, because the hours of one day are alike).
- Last row against the row before: 4.0 bikes worse, range -4 to 12. We can't say which one is better.
- The last guess has a small advantage: it sees the test weeks up to seven days ago. The others stop on 10 September.
- We chose eight weeks before we looked at the result, and didn't try other lengths. A better length may exist, but to find it on the test weeks wouldn't be fair.
- Washington had Hurricane Sandy at the end of October. The table has one hour for 29 October and eleven for 30 October. At 17:00 on 30 October the guess was 807 bikes, the truth 124.

Limits: one city, one test period, autumn. The "company" with its 70 bikes in the video is made up.
