# Which step was it?

After a failure, can an AI say which step was to blame? (The Frontier, episode 25; Claude Haiku 5.5, 22 December 2026.) The question comes from
PinPatch (arXiv 2612.25716). There, small models named the faulty step of failed runs hardly better than random order. This is a small,
artificial version, not a reproduction of that system.

- `diagnose.py`: 60 made-up workshops make glue in 8 steps with two settings each. In every workshop, one setting of one step, drawn at random,
  spoils the glue. Also, 1 run in 10 fails for another reason. The model puts the 8 steps in the order in which it would change them, and says how
  sure it is of its first choice.
- `count.py` → `results.json`. We know the guilty step, so no model has to judge.
- `60-claude-haiku-5-5.json`: all workshops, runs and answers.

```
python diagnose.py 60 claude-haiku-5-5 200 && python count.py 60-claude-haiku-5-5.json
```

| What the model sees | Tries until the guilty step (mean) | First try right | "I am … sure" (mean) |
|---|---|---|---|
| random order (calculated) | 4.5 | 1 in 8 | – |
| the failed run | 4.72 | 5 of 60 | 39% |
| + the step where the glue first looked grey | 3.12 | 17 of 60 | 51% |
| the failed run + 12 earlier runs | 1.00 | 60 of 60 | 83% |
| all of it | 1.00 | 60 of 60 | 79% |
| no model: from the grey step backwards | 2.03 | 24 of 60 | – |
| no model: counting in the 12 runs | 1.02 | 59 of 60 | – |

How many earlier runs does counting need? First try right, in 4,000 calculated workshops each: 24% with 1 run, 41% with 2, 70% with 4, 85% with
6, 93% with 8, 99% with 12.

Notes:

- With only the failed run, nobody can know the answer. So "not better than random" isn't a mistake of the model. But its answers don't look
  like guesses: it blamed the heating first in 53 of 60 workshops, and the heating was guilty in 6.
- With the grey clue, the model started with the grey step in 43 of 60. That is a sensible start, because the grey step was guilty in 24. But after
  that, it often went back to the heating. Going back step by step from the grey one would have been faster (2.03 tries).
- This is the second run. In a first run (60 other workshops), the prompt didn't list both settings of each step, and the grey sign of late steps
  was always at the last step. We repaired both. The first run gave the same picture: 4.47 tries with the failed run, 3.42 with the clue, 1.02
  with the earlier runs.
- The rules are random, so knowledge about real glue can't help. In real work, it often does, and a log with an error message can point straight
  to the cause. We didn't test that.
- One small model, one kind of task, only one guilty setting, and settings that don't act together.
