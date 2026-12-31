# The whole scoreboard

Every method of the series on eight weeks that no episode had used: 6 November to 31 December 2012. (Classic Machine Learning, episode 14, 31 December 2026.)

```
python final.py rehearsal     # the old test weeks: gives the numbers of episodes 1 to 13; needs only NumPy, about 80 seconds with 6 processes
python final.py sealed        # the closed weeks; also asks two language models through the `claude` command line (costs about 2.40 US dollars)
python why.py                 # questions asked afterwards (about 4.20 US dollars)
python holiday.py             # one more question asked afterwards; NumPy only
```

`final.py` with all methods and settings was pushed to this repository (commit `be8633a`) before the closed weeks were opened. Nothing was changed afterwards. All methods learn from everything before 6 November 2012.

Wrong by, in bikes per hour, with 95% ranges over whole days:

| Method | Old test weeks | **Closed weeks** | Time to learn and guess (one core) | Size |
|---|---|---|---|---|
| **bigger language model** (Claude Sonnet 5.6, reads two weeks as text) | 37 (14 days only) | **35.2** (30 to 41) | 7 s and 4 US cents for each day | |
| small language model (Claude Haiku 5.5) | 74 (14 days only) | 53.0 (47 to 59) | 9 s and 0.3 US cents for each day | |
| boosting | 44.9 | 56.7 (47 to 68) | 16 s | 105,794 tree nodes |
| forest | 41.3 | 57.8 (47 to 70) | 398 s | 3.9 million tree nodes |
| forest and network, averaged | **39.1** | 58.1 (47 to 70) | 402 s | |
| network | 39.7 | 62.2 (52 to 74) | 4 s | 14,405 weights |
| line, better columns | 47.7 | 68.2 (57 to 81) | 0.3 s | 126 weights |
| one tree | 53.8 | 74.8 (64 to 86) | 0.2 s | 1,681 nodes |
| simple guess (hour and kind of day, last 8 weeks) | 57.9 | 108.0 (92 to 125) | 0.02 s | 48 averages |
| line, plain table | 155.1 | 124.7 (120 to 130) | 0.02 s | 9 weights |
| average of the past | 199.5 | 139.4 (134 to 146) | | 1 |

- We expected "forest and network" to win. It didn't. Boosting, forest and the pair can't be told apart (forest against boosting: 1.0, range −1.5 to 3.8).
- The bigger language model is better than boosting by 21.5 (13 to 31).
- Nearly all methods guess too many bikes: winter came, and fewer people rented bikes on holidays.

## Why did the language model win? (asked after opening)

| Wrong by | All | Holiday times (238 hours) | Other days |
|---|---|---|---|
| bigger language model | 35 | 44 | 33 |
| the same, without month and day number in the text | 53 | 112 | 41 |
| the same, all known bikes × 1.7 | 36 | | |
| boosting | 57 | 115 | 44 |
| boosting with a column "holiday time" | 55 | 103 | 44 |
| forest | 58 | 127 | 43 |
| forest with a column "holiday time" | 57 | 120 | 43 |
| network | 62 | 129 | 48 |
| network with a column "holiday time" | 51 | 56 | 50 |

Holiday times: 22 and 23 November and 24 to 31 December. The known hours contain only one such season (2011).

- Most of the lead comes from the date. Without month and day number, the language model isn't clearly better than our methods (forest: 4.5 worse, range −0.1 to 9.4).
- It uses the date, although nobody told it what the days mean. That fits knowledge about Thanksgiving and Christmas. But the table is public, and we can't exclude that the model has seen it. The × 1.7 check only shows that it
  doesn't repeat stored numbers.
- On the other days it's still better than the forest by about 10 (3 to 17).

Limits: one city, one winter, one answer of the language model for each day. All methods get the real weather of each hour, not a forecast. Everything in the second table was decided after we had seen the results.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0.
