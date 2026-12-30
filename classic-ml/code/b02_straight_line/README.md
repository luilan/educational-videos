# The best straight line

Linear regression from scratch, on the bike table. Does it beat the simple guesses of episode 1? (Classic Machine Learning, episode 2, 30 December 2026.)

```
python line.py        # needs only NumPy; writes results.json
```

Data, split and error are the same as in episode 1 (`../data.py`; past until 10 September 2012, test from 11 September to 5 November 2012).

| Method | Wrong by (bikes an hour) | 95% range | On average too low by |
|---|---|---|---|
| average of the past (episode 1) | 199.5 | 190 to 209 | 107.5 |
| line: temperature | 185.5 | 177 to 194 | 103.7 |
| line: all columns but the date | 156.4 | 150 to 164 | 105.9 |
| line: all columns | 155.1 | 149 to 161 | 42.4 |
| line: all columns, only the last 8 weeks of the past | 150.6 | 144 to 157 | 0.4 |
| **average by hour and kind of day, last 8 weeks (episode 1)** | **57.9** | 50 to 66 | 3.1 |

"All columns": temperature, humidity, wind, weather (1 clear to 4 storm), workday, hour, month, days since the start.

- The line with temperature: 50.6 bikes at 0 °C, and 8.16 more for each degree.
- **Two ways, one result:** solving XᵀX w = Xᵀy, and gradient descent (columns scaled, 3,000 steps), give the same guesses to four decimals. For the temperature alone,
  the squared error is within 1% of the best after 12 steps.
- The date column lets the line see the growth (too low by 42 instead of 106), but the error hardly changes. The main problem is another one: the hour is only
  a number, so the line can't have a peak at 8 and another at 17.
- **Weights are not causes:** in the line on recent data, one step worse weather has the weight +36.3. On its own, worse weather means fewer bikes in the same weeks
  (289, 277 and 265 for clear, mist, and light rain). Without the column humidity, the weight is +18.6; with the weather as the only column, -11.8. It depends on which other columns
  are there.

Notes: the readme in the UCI zip file says that `temp` is divided by 41; the UCI web page gives (t + 8) / 47. The page's formula fits better to the frost of January 2011, so we use it.
This changes only the numbers per degree, not the errors. Least squares looks for the smallest *squared* error, but our scoreboard uses the plain distance.
