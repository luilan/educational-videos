# Don't stop at the good moment

Two buttons that are exactly equal. If you look at the numbers often enough, one of them "wins". (Why? Cause and Effect, episode 6, 31 December 2026.)

```
python looks.py        # needs only NumPy, a few seconds and about 1 GB of memory; writes results.json
```

A made-up shop: 20,000 visitors, and a coin sends each to the blue or the orange button. In 10% of the visits, somebody clicks, for both buttons. A button "wins" if the difference is so large that chance alone makes it in fewer than 5 of 100 tests, *for one look*
(|z| > 1.96). With more looks, we stop at the first winner. 20,000 tests for each number.

| Looks | False winners, usual limit | Stricter limit | False winners, stricter limit |
|---|---|---|---|
| 1 | **5%** | 1.96 | 5% |
| 2 | 9% | 2.15 | 5% |
| 5 | **14%** | 2.39 | 5% |
| 10 | 20% | 2.55 | **5%** |
| 20 | **25%** | 2.67 | 5% |
| 100 | **37%** | 2.87 | 5% |
| 1,000 | 52% | 3.02 | 5% |

**86%** of the winners from 100 looks would be gone at the planned end.

**If one button is really better** (11.5% instead of 10%):

| Plan | Finds it | Visitors, middle | Visitors, average | Reported difference (truth: 1.5 points) |
|---|---|---|---|---|
| One look at the end | **93%** | 20,000 | 20,000 | 1.6 |
| 10 looks, stricter limit | **86%** | **10,000** | 11,250 | 2.1 |
| 100 looks, stricter limit | 80% | 11,000 | 11,390 | 2.5 |

So the stricter limit saves many visitors, but it misses the better button more often, and a test that stops early still exaggerates the difference (the winner's curse of episode 5).

How the stricter limits were found: by simulation of 20,000 other tests with equal buttons, so that 5% of them cross the limit at any of the looks. The number of looks has to be fixed before the test. This is the idea of Pocock's group sequential test (1977). There are also
methods that allow you to look at any time.

What was chosen: the twenty tests on screen are the first twenty of the 20,000 (9 winners with 100 looks, 0 at the end). The single line in the video is the first of these twenty that crosses a limit.
