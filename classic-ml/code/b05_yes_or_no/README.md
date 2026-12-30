# Yes or no

Logistic regression from scratch: a method that answers with a probability. (Classic Machine Learning, episode 5, 30 December 2026.)

```
python logistic.py        # needs only NumPy; writes results.json
```

Data: Bank Marketing (S. Moro, P. Rita, P. Cortez, UCI 222, `bank-full.csv`), CC BY 4.0. `../data.py` downloads it. Columns: only what the bank knows before the call
(age, job, balance, loans, education, earlier offers), not the length of the call (episode 4).

One model learns from 27,126 customers and has two tests. "Same time": 9,042 other customers from the same months. "Later": the last 9,043 customers.

**Is the probability true?** Customers with about the same guess, and how many of them really said yes:

| Same time: guess | really | customers | | Later: guess | really | customers |
|---|---|---|---|---|---|---|
| 2.5% | 1.5% | 891 | | 2.5% | 13.8% | 130 |
| 4.4% | 4.4% | 3,588 | | 4.8% | 15.7% | 2,044 |
| 7.7% | 7.9% | 3,128 | | 7.9% | 23.1% | 3,281 |
| 12.3% | 12.0% | 1,364 | | 13.2% | 37.5% | 2,264 |
| 28.4% | 30.4% | 56 | | 31.7% | 68.2% | 741 |
| 44.8% | 53.3% | 15 | | 47.4% | 70.0% | 583 |

**Is the order right?** Yes among the 904 customers with the highest guesses:

| | by chance | straight line | logistic |
|---|---|---|---|
| same time | 61 | 143 | 146 |
| later | 286 | 622 | 623 |

**Log loss** (the penalty per customer, smaller is better): same time 0.235 against 0.246 for one constant number; later 0.692 against 0.900.

- In the later months, 32% said yes instead of 7%, so all guesses are too low. If you know the new share of yes, one number added to every sum repairs most of it: 16% → 16%,
  28% → 28%, 62% → 62% (log loss 0.556). In real use you don't know this share in advance, only after some calls.
- The straight line is below zero for 84 of the 9,042 customers (smallest: -2.5%). For the order alone it is as good as logistic regression here.

Limits: one table, one random choice of the learning customers, no error bars in the tables; the last two groups of the first test are small (56 and 15 customers). The dataset doesn't
say why more people said yes later: it can be another choice of customers, or other times.
