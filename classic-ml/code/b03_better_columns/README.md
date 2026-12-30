# Give it better columns

The same linear regression as in episode 2, but with a better table. (Classic Machine Learning, episode 3, 30 December 2026.)

```
python columns.py            # the trial period only: here we chose the columns
python columns.py --test     # also the test weeks; writes results.json
```

Data and test weeks as in episodes 1 and 2. **Trial period:** 17 July to 10 September 2012 (the last eight weeks of the past). There, the method learns only from the hours before.

| Columns | Number of weights | Trial | Test, wrong by (bikes an hour) | 95% range | Better than the simple guess by |
|---|---|---|---|---|---|
| simple guess (episode 1) | | 44.5 | 57.9 | 50 to 66 | |
| raw columns (episode 2) | 9 | 152.2 | 155.1 | 149 to 161 | -97.1 |
| each hour its own column | 32 | 112.0 | 110.2 | 104 to 117 | -52.3 |
| each hour of workdays and of free days | 55 | 85.1 | 87.6 | 82 to 93 | -29.6 |
| and growth for each of them | 102 | 45.3 | 52.0 | 47 to 58 | 5.9 (2 to 11) |
| **and weather for each part of the day** | 126 | **39.0** | **47.7** | 43 to 53 | **10.3 (5 to 16)** |
| *side test:* 55 columns, only the last 8 weeks | 55 | 42.5 | 61.8 | 57 to 67 | -3.8 |
| *side test:* all columns, only the last 8 weeks | 126 | 43.7 | 65.6 | 58 to 74 | -7.6 |

- From the second row of columns on, the weather has six columns: temperature, its square, humidity, wind, mist, and rain or snow (the three hours of the past with heavy storm count as rain).
  Guesses below 0 are set to 0. A tiny number (0.001) on the diagonal keeps the equation solvable.
- **Rain:** in the 94 test hours with rain or snow, the simple guess is wrong by 129 and our line by 68. In the other 1,214 hours, by 52 and 46.
- On 30 October at 17:00, after the hurricane, the line says 472 bikes (simple guess 807, truth 124). It has never seen a hurricane.
- The line is still too low on average, by 23 bikes. Growth isn't a straight line.
- On the trial period we also compared 4 to 52 weeks of past and a stronger diagonal (3 instead of 0.001). The best was the row in bold, so we took it before we opened the test weeks.
- The final weights are learned from the whole past, including the trial period.

Limits: the line gets the real weather of each hour. A real forecast has only a weather forecast. One city, one autumn.
