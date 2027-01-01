# Don't control for everything

Holding a column equal can repair a mistake, or create one. (Why? Cause and Effect, episode 10, 1 January 2027.)

```
python control.py       # needs only NumPy, a few seconds; writes results.json
```

**1. Two dice.** 600,000 throws. All throws: correlation 0.00. Only throws with a sum of 9 or more: −0.50. Only throws with the sum 7: −1.

**2. A school with an entrance exam.** In the toy town, talent and hard work are independent. The school takes the 20% with the highest sum of both.

| Correlation of talent and hard work | Town | In the school |
|---|---|---|
| The 400 children on screen (seed 100) | 0.02 | **−0.62** |
| Average of 1,000 towns with 2,000 children | 0.00 | **−0.64** |

The exam is a common result of both, a *collider*. Who looks only at one value of a collider connects its causes.

**3. A language course.** The truth: the course brings **10 points**, 8 through new words, 2 directly. Three more columns:

- *drive* came before, and moves the course, the words and the test (a confounder)
- *words* are in the middle between course and test
- *club* is a common result: it takes people from the course and people with a good test (77% of the people from the course are in it, 7% of the others)

We estimate the effect with a straight line (least squares). Average of 1,000 worlds with 2,000 people each; in brackets, the middle 95% of the worlds:

| Held equal | The course brings | Explained (R²) | If a coin decides about the course |
|---|---|---|---|
| nothing | 17.9 (17.1 to 18.8) | 46% | **10.0** |
| **drive** | **10.0** (9.2 to 10.8) | 65% | **10.0** |
| words | 2.6 | 77% | −0.3 |
| club | 7.1 | 63% | 2.2 |
| drive, words | 2.0 (1.3 to 2.8) | 79% | 2.0 |
| drive, club | 3.9 (3.2 to 4.7) | 73% | 4.7 |
| words, club | −0.6 | 81% | −2.1 |
| everything | **−0.8** (−1.5 to −0.1) | **83%** | 0.0 |

The line that explains the most has the wrong answer. "Explained" measures how well the test is predicted, not if the effect is right.

With drive and words held equal, the 2 is the right answer to *another* question: what does the course bring directly, without the new words? That works here because nothing hidden moves both the words and the test.

**4. The exception.** "Hold equal what came before" isn't perfect. In another world, one hidden thing moves the course, another one moves the test, and a column from *before* the course is a common result of both. Nothing held equal: 10.0, correct. With the earlier column: 5.3. (This is called M-bias. We made it strong on purpose.)

**Limits.** All relations here are straight lines, and we know all the arrows, because we drew them. In real life, the arrows are a guess that has to be defended, and the data alone often can't decide between two drawings (see episode 3). We tried a more extreme club first (79% and 1%); we made it milder, and with everything held equal, the course came out at −1.8 in that version.
