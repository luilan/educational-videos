# 88% right, and useless

How to score a yes-or-no method, and where to put the limit. (Classic Machine Learning, episode 6, 30 December 2026.)

```
python limit.py        # needs only NumPy; writes results.json (about 15 seconds)
```

Data: Bank Marketing (S. Moro, P. Rita, P. Cortez, UCI 222, `bank-full.csv`), CC BY 4.0. The method is the logistic regression of episode 5. All 45,211 customers get a guess from a
model that never saw them: five random parts, learn from four, guess the fifth. We call everybody whose guess is at least the limit. **The money is our own example, not the bank's:** a
call costs 5 euros, a yes brings 50.

| Rule | Right | Calls | Hits | False alarms | Recall | Precision | Euros |
|---|---|---|---|---|---|---|---|
| always no | 88.3% | 0 | 0 | 0 | 0% | – | 0 |
| limit 50% | 89.3% | 1,335 | 893 | 442 | 17% | 67% | 37,975 |
| limit 20% | 86.0% | 4,878 | 1,920 | 2,958 | 36% | 39% | 71,610 |
| limit 10% | 62.0% | 19,582 | 3,835 | 15,747 | 73% | 20% | 93,840 |
| limit 5% | 35.1% | 33,687 | 4,820 | 28,867 | 91% | 14% | 72,565 |
| call everybody | 11.7% | 45,211 | 5,289 | 39,922 | 100% | 12% | 38,395 |

- A call is worth it when p x 50 is more than 5, so the limit is cost / gain = 10%. We chose it before looking. On this table, 12% would have earned a little more (96,030).
- How sure is it? We resampled blocks of 1,000 customers. The 10% limit earns more than the 50% limit by 55,865 (range 9,844 to 108,913), and more than 5% by 21,275
  (12,064 to 30,030). Against 20% the difference is 22,230, but the range includes zero (-4,795 to 52,452).
- A customer who says yes has a higher guess than one who says no in 74% of all pairs (this number is called AUC).

**The last 20% of the customers, as in real use** (learned from the first 80%; 32% say yes, so "always no" is right for only 68%):

| Rule | Euros |
|---|---|
| limit 50% | 5,220 |
| limit 10% | 70,030 |
| call everybody | 97,585 |

The guesses are too low there (episode 5), so the rule calls too few people.

Limits: the five parts are random, so the first table is a test on the same months, and easier than real use. Real money has more parts than one cost and one gain.
