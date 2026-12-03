# Evaluating LLMs, Hands-On, episode 14 · Can We Trust the Leaderboard? (series finale)

Five systems answer episode 1's arithmetic word problems (`leaderboard.py`):

- **A** Qwen2.5-0.5B-Instruct, three solved examples (chat template)
- **B** Qwen2.5-0.5B (base model), three solved examples (plain text)
- **C** Qwen2.5-0.5B-Instruct, "think step by step" (256 tokens, last number)
- **E** system A with the prompt that won episode 8's search on these test questions
- **F** system A fine-tuned on the 200 test questions with their answers (plus 300 paragraphs of ordinary text, 3
  epochs, as in episode 6)

Scored on **test** (bench.json, 200), **fresh** (200 new questions from the same templates, seed 1) and **reworded**
(`reworded.py`: 200 questions with the same kinds of arithmetic in five new templates, seed 7), e.g.:

- add: A jar holds 62 marbles. Farid puts 46 more marbles into it. How many marbles are in the jar now? (108)
- times: Luca has 8 folders, and each one contains 5 stickers. What is the total number of stickers? (40)
- two steps: At the start of the day Elif owned 71 apples. In the morning Elif bought another 16, and in the evening 16 were lost. How many apples did Elif own at the end of the day? (71)
- distractor: Jonas is 41 years old and collects stamps. Jonas already has 30 stamps and receives 52 as a gift. How many stamps does Jonas have? (82)

```bash
pip install -r requirements.txt
python leaderboard.py 12   # ~2.5 h on a busy CPU → leaderboard.json
python reworded.py 12      # ~1 h → reworded.json
python analyze.py          # → analysis.json
```

A larger model, Qwen3-4B, was left out: in bfloat16 on this CPU it needed over a minute per question.

Results (2026-12-03): score (95% bootstrap interval) and rank.

| | System | Test | Fresh | Reworded |
|---|---|---|---|---|
| A | chat model, 3 examples | 62.0% (55.5–68.5) #4 | 61.5% (55.0–68.5) #3 | 60.5% (53.5–67.0) #4 |
| B | base model, 3 examples | 55.5% (48.5–62.5) #5 | 54.5% (47.5–61.0) #5 | 68.5% (62.0–75.0) #2 |
| C | chat model, step by step | 97.0% (94.5–99.0) #1 | 96.5% (94.0–99.0) #1 | 100.0% (100.0–100.0) #1 |
| E | A + prompt chosen on the test | 63.5% (56.5–70.0) #3 | 59.0% (52.0–65.5) #4 | 63.0% (56.5–69.5) #3 |
| F | A fine-tuned on the test | 85.0% (80.0–89.5) #2 | 82.0% (76.5–87.0) #2 | 57.5% (50.5–64.5) #5 |

Label formats (test / fresh), three solved examples:

| System | Q:/A: | Question:/Answer: | Problem:/Solution: |
|---|---|---|---|
| A | 53.5% / 51.5% | 53.5% / 54.5% | 57.5% / 55.0% |
| B | 58.0% / 60.0% | 55.5% / 54.5% | 56.0% / 55.5% |

Paired differences in points (95% paired bootstrap):

| Pair | Test | Fresh | Reworded |
|---|---|---|---|
| F-A | +23.0 (+16.0 to +30.0) | +20.5 (+14.5 to +26.5) | -3.0 (-9.0 to +3.0) |
| E-A | +1.5 (-3.0 to +6.0) | -2.5 (-6.5 to +1.0) | +2.5 (-1.0 to +6.5) |
| A-B | +6.5 (+1.5 to +11.5) | +7.0 (+2.0 to +12.0) | -8.0 (-13.0 to -3.5) |
| C-F | +12.0 (+6.5 to +17.5) | +14.5 (+8.5 to +20.5) | +42.5 (+36.0 to +49.5) |

Only C's lead survives every check. E's edge over A is within noise on the test; F's second place survives fresh
questions from the same templates and vanishes on reworded ones (last place); A's lead over B reverses on reworded
questions and with the Q:/A: labels.
