# Can AI really see? Thirty pictures and twenty puzzles

We drew every picture ourselves (`pictures.py`, `puzzles.py`) and showed each one to Claude Haiku 5.5 in three new chats, on
22 Dec 2026. The model could think before it answered, as in a normal chat.

| Pictures | Right |
|---|---|
| 10 familiar things, drawn the usual way | 30 of 30 |
| the same 10 things, with one or two extra parts | 27 of 30 |
| 10 pictures with 4 to 46 scattered apples | 30 of 30 |
| 10 clocks | 26 of 30 |
| 10 tangles: follow a line to its end | 22 of 30 |

- The 3 misses on familiar things are all the same picture: a guitar with seven strings. The reply was "6" each time.
- Clocks count as right only if the minute is exact. One of the 4 misses was off by one minute (3:50 for 3:51). The other 3 are one
  clock: it shows 11:39, and the reply was 7:58 each time, which is what you get if you swap the two hands.
- Tangles: we threw away drawings where two lines run along each other, or where three meet in one place, because a person would
  have to guess there too. A blind guess is right 1 time in 4.
- We also asked about the first 30 pictures with an extra sentence: "Count only what is really drawn" (`haiku_careful.json`). It
  did not help: 84 of 90, against 87 of 90 without it.
- Our drawings are simple and clean. Photos are harder. One model and 50 pictures don't tell you about every AI.

```
pip install -r requirements.txt
python pictures.py && python puzzles.py
CLAUDE_BIN=claude python ask_claude.py haiku            # then: haiku puzzles, haiku careful
```
