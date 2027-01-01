# The whole detective

Six made-up cases with a hidden truth. (Why? Cause and Effect, episode 14, 1 January 2027.)

**State: opened.** The order of the steps is in the history of this repository:

1. Commit `ddb7b4e`: the data (`cases.json`), the plan (`detective.py`: which method for which kind of case, and when to say "can't tell") and the fingerprint of the truth (`seal.txt`, SHA-256). `seal.py` had drawn the cases with a secret seed and hadn't shown the truth.
2. Commit `e93f404`: our answers (`answers.json`, from `solve.py`), before the truth was opened.
3. The commit after that: the truth (`truth.json`, with the seed). `open_truth.py` checks that the fingerprint fits and that the seed gives exactly the same cases again. It writes `results.json`.

## The six cases

| Case | Trap | Quick answer (95% range) | Our answer (95% range) | Truth |
|---|---|---|---|---|
| tea | people choose it themselves | −1.9 (−3.9 to −0.0) | −8.4 (−9.9 to −7.0) | −7.7 |
| course | 202 start, 113 finish | 1.3 (−1.0 to 3.5) | −0.9 (−2.8 to 1.0) | 0 |
| apps | the best of 20 | 3.2 (−0.5 to 6.9) | 0.8 (−1.1 to 2.6) | 0 |
| coach | only the worst shops get one | 20.8 (18.3 to 23.3) | 6.3 (3.0 to 9.5) | 7.8 |
| free bus | the gap to the twin was already growing | 49.0 (30.6 to 67.5) | can't tell (the twin method alone: 33, 25 to 40) | 15.3 |
| vitamin | own choice, nothing known from before | 5.8 (4.0 to 7.6) | can't tell | 0 |

Verdicts are "works", "harms" or "no clear effect"; the last one counts as right only if the truth is 0. The quick verdict is right in 5 of 6 cases, but its range holds the truth in only 2 of 6. Ours is right in all 4 cases where we give one.

## Skill or luck? 12,000 new cases (`many.py`, 2,000 of each kind, seed 14)

| | Quick answer | Our answer |
|---|---|---|
| verdict right | 50.3% | 94.9% (when we give one) |
| truth inside the range | 21.6% | 93.1% |
| "can't tell" | never | 24.2% |

Verdict right by kind, quick and ours: tea 40% and 98%, course 71% and 97%, apps 73% and 97%, coach 36% and 92%, free bus 41% and 87%, vitamin 41% and always "can't tell". The details are in `many.json`.

## Limits

- We wrote the program. We knew the six kinds of cases, their traps and the rules of their worlds; only the drawn effects were hidden. In real life, nobody tells you which trap it is.
- In about half of the worlds the true effect is 0. With another mix, the percentages are different.
- The check for the free bus doesn't find every false twin: our range holds the truth in only 80% of these cases, and if the truth is 0, we still find an effect in about 20%.
- For the vitamin, our plan always says "can't tell". That's never wrong, and never an answer.

## Run

`python open_truth.py` (fingerprint, same cases, table), `python many.py` (12,000 cases). Don't run `seal.py` again: it draws new cases with a new seed.
