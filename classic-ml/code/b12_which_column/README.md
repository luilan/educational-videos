# Which column matters?

Shuffle a column, and see how much worse a method gets. (Classic Machine Learning, episode 12, 31 December 2026.)

```
python importance.py        # needs only NumPy; 12 forests, about 11 minutes with 6 processes; writes results.json
```

The method is the random forest of episode 9 (200 trees, plain bike table, wrong by 41.3 bikes an hour on the test weeks). Two questions for each column:

- **Shuffle:** mix this column in the test table, and let the *same* forest guess again (average of ten shuffles).
- **Remove:** take the column out of the table, and grow a *new* forest without it.

How many bikes an hour is the forest worse (with the 95% range over days)?

| Column | Shuffle | Remove | Share of the work inside the trees |
|---|---|---|---|
| hour | 192.0 (180 to 203) | 122.8 (111 to 135) | 57% |
| workday | 55.5 (48 to 63) | 49.6 (41 to 59) | 7% |
| humidity | 14.3 (11 to 17) | 5.2 (2 to 8) | 4% |
| temperature | 13.8 (11 to 17) | 7.8 (2 to 14) | 11% |
| weather | 4.0 (3 to 5) | 1.9 (0 to 4) | 2% |
| wind | 0.1 (0 to 1) | -0.5 (-1 to 0) | 1% |
| month | 0.0 | 0.2 (0 to 1) | 1% |
| **day number** | **0.0** | **55.5 (48 to 63)** | 17% |

**Why 0 for the day number?** The known hours have the day numbers 0 to 618, the test weeks 619 to 674. Every question of a tree about the day has a limit below 619, so all the test days get the same answers. Mixing them
changes nothing. But without this column, the forest doesn't know that the rental has grown, and its guesses are too low. When we shuffle on 1,308 *known* hours, the day number has +50.

**Copies.** With a second copy of a column in the table:

| | Alone, no copy | The column | Its copy | Both shuffled together |
|---|---|---|---|---|
| hour | 192.0 | 91.1 | 100.5 | 195.7 |
| temperature | 13.8 | 4.9 | 5.2 | 16.7 |

The forest itself is about as good with a copy of the hour (41.0), and a little worse with a copy of the temperature (44.8).

Limits: a shuffled row can be impossible (rush hour at 3:00 in the morning, or 25 degrees in a winter night), so the method is asked about things it has never seen. Importance is about this forest and these rows. It
says nothing about causes.
