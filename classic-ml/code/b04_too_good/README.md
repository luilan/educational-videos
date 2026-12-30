# Too good to be true

Three ways to a wonderful score that is worth nothing. (Classic Machine Learning, episode 4, 30 December 2026.)

```
python leaks.py        # needs only NumPy; writes results.json
```

Data: Bike Sharing (UCI 275) and Bank Marketing (S. Moro, P. Rita, P. Cortez, UCI 222, file `bank-full.csv`), both CC BY 4.0. `../data.py` downloads them.

**1. The answer in a column** (bikes, the line and the test weeks of episode 3)

| Columns | Wrong by (bikes an hour) |
|---|---|
| honest | 47.7 |
| plus `registered` (riders with a subscription, 82% of all rentals in the test weeks) | 15.4 |
| plus `registered` and `casual` (all other riders) | 0.0 |

**2. The random split** (bikes). "Neighbours": the average of the nearest known hour before and the nearest known hour after.

| Test hours | Neighbours | Our line (episode 3) |
|---|---|---|
| 1,308 hours picked at random | 38.3 | 37.4 |
| the later weeks of the scoreboard | 229.3 | 47.7 |

Our line also looks better on the random test. Part of the reason is that these hours have fewer rentals on average (190 against 288 an hour), so compare within a row, or the same
method between the rows, with care. In the later weeks, "neighbours" has only one neighbour, the last known hour (late in the evening of 10 September), so it always says the same.

**3. A column from the future** (bank). Did the customer say yes?

| Length of the last call | Customers | Yes |
|---|---|---|
| under 1 minute | 4,659 | 0.2% |
| 1 to 5 minutes | 28,223 | 6% |
| 5 to 10 minutes | 8,527 | 19% |
| over 10 minutes | 3,802 | 48% |

We also ranked the last 20% of the customers (9,043, in order of time) with linear regression that learned from the first 80%, and counted the yes among the first 904:

| Columns | Yes among the first 904 |
|---|---|
| by chance | 286 |
| only the length of the call | 599 |
| what the bank knows before the call | 631 |
| both | 676 |

So one column that nobody can know is almost as good as everything that the bank knows. The gain from adding it is not huge here (45 customers), but it isn't real. The
description in the same download (`bank-additional-names.txt`) says so, too: use the length only for comparison, not for a realistic model.

Limits: `calls` (the number of calls in this campaign) includes the last call, so it is a very small leak, too. Our bike line uses the real weather instead of a forecast.
