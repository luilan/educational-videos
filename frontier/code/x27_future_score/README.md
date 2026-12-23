# Best today, best tomorrow?

A model improves by training on its own checked answers. We have several versions of it: which one should we keep, the one with the best score
now, or another one that will learn more later? (The Frontier, episode 27; 23 December 2026.) The question comes from PRELUDE (arXiv 2612.30693).
This is a tiny, artificial test. It is not a reproduction of the paper, and we didn't run its method.

- `loop.py`: a small transformer (2 layers, width 64) gives the last digit of the sum of 2 to 9 digits. It can answer at once ("quick") or write
  every running total first ("steps"). It samples answers, a checker keeps those with the right result, and it trains on them.
- From each starting point we make three versions with 32 training steps: `default` (trains on whatever it wrote), `quick` (only quick answers)
  and `steps` (only answers with steps). Each then goes on for 96 rounds, three times on its own answers and once on the answers of `default`.
- `choose.py`: four ways of choosing a version, all judged on two continuations that no chooser has seen.
- `results.json`: 30 starting points. `PLAN_BEFORE_THE_RUN.md` was written before this run.

```
OMP_NUM_THREADS=1 python loop.py 30 2000 results.json 10 && python choose.py results.json      # about 4 hours with 10 processes
```

| Right answers | now | after 96 rounds, own answers | after 96 rounds, answers of `default` |
|---|---|---|---|
| default | 54.6% | 78.0% | 78.8% |
| quick | 55.2% | 78.3% | 79.4% |
| steps | 29.2% | 56.1% | 79.3% |

| Choose by | right later | difference from "best score now" (95% range) |
|---|---|---|
| best score now | 78.2% | |
| 8 rounds on own answers | 78.1% | −0.2 points (−1.0 to +0.6) |
| 96 rounds on own answers | 78.1% | −0.1 points (−1.0 to +0.6) |
| 96 rounds on the answers of `default` | 72.9% | −5.3 points (−9.4 to −1.8) |

What we saw:

- **The ranking didn't turn around.** `steps` was never the best version after 96 rounds, averaged over its three continuations.
- **Some jumps were a change of method.** In 34 of its 90 continuations, `steps` wrote mostly quick answers at the end. These reached 78.5% on
  average. The other 56 reached 42.5%.
- **The same lessons made the versions alike.** On the answers of `default`, which are quick, `steps` gave up its steps within the first round. So this
  trial can't say how a version would do on its own.

History of this test, because it matters for how much you believe it:

1. `first_attempt/`: another task (adding numbers with 1 to 5 digits). With 8 rounds, 28 of 100 pairs of versions changed their order. With 24
   rounds, 56 of 100 did, which is what chance gives, and some runs collapsed. We stopped using it.
   (`loop.py` there is the 24-round program. The 8-round one had a "hard" version instead of "edge", and a learning rate 3 times as high for "fast".)
2. `pilot_32_rounds.json`: the task of this folder with 32 rounds, 10 starting points and two more versions ("easy" and "fast"). We tuned the first
   training so that quick answers are better now, while steps could pay off on long lists later. The best score now was a good guide here too.
3. Because `steps` jumped in a few continuations, we tripled the rounds, wrote down the plan, and ran 30 new starting points once.

Limits: we built the task so that steps could win later, and they didn't. That says little about large language models. The paper reports changes of
order with real ones, and proves that they can happen. PRELUDE also differs from our "same lessons" trial: it makes a prediction from a few
probes, tries at most one alternative on its own material, and keeps it only if a separate test confirms the gain.
