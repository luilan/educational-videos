# The hidden third

Ice cream sales and swimmers go up together, but neither causes the other: warm days move both. (Why? Cause and Effect, episode 2, 31 December 2026.)

```
python town.py        # needs only NumPy, about 6 seconds; writes results.json
```

The town is made up, so we know the truth. A summer has 120 days. Temperature: normal, 24 °C on average, spread 4. Ice creams = 40 × temperature − 200 + chance. Swimmers = 30 × temperature − 300 + chance, and in the second town + 0.2 × ice creams.

**Extra swimmers that come with 100 more ice creams** (least squares; middle of 2,000 summers, and the range of the middle 95%):

| What is held equal | Town 1, truth 0 | Town 2, truth 20 | Town 3, truth 0, school holidays move both |
|---|---|---|---|
| nothing (simple line) | **54** (44 to 63) | **74** (64 to 83) | 64 (55 to 73) |
| groups of days, 8 °C wide | 29 | 49 | 56 |
| groups, 4 °C wide | 13 | 33 | 52 |
| groups, 2 °C wide | 4 | 24 | 51 |
| groups, 1 °C wide | 1 | 21 | 50 |
| the temperature | **0** (−14 to 14) | **20** (6 to 34) | **50** (39 to 62) |
| temperature from a thermometer with a typical error of 2 °C | **25** (11 to 39) | 45 | 55 |
| temperature from a thermometer with a typical error of 4 °C | 42 | 62 | 60 |
| temperature and holidays | 0 | 20 | **0** (−14 to 14) |

**Correlation between ice cream and swimmers:** 0.71 for all days, 0.05 inside groups of 2 °C (middle of 2,000 summers). In the summer of the video: 0.74 and 0.05.

**The test:** the same summer again (same weather, same chance) with 200 free ice creams a day. Swimmers per day in town 1: 419 and 419, exactly the same, because we built the town without an arrow from ice cream to the pool. Town 2: 566 and 606.

What this shows, and what it doesn't:

- Holding the temperature equal works here because we know what the third thing is, measured it well, and its effect is a straight line.
- One summer is still uncertain. In town 2, a single summer gives anything from about 6 to 34, although the truth is 20.
- Groups that are too wide leave a part of the false effect. The error of the thermometer does the same.
- The holidays can only be removed if somebody wrote them down. The table itself doesn't show that a column is missing.
- Holding *more* columns equal isn't always better. That's episode 10.

The summer in the video is one summer (seed 24). In 21 of its days, between 24 and 26 °C, the correlation is still 0.43, by chance; all groups together give 0.05. The simple model allows a few impossible days in the 2,000 summers (fewer than 0 swimmers in 0.2% of the days).
