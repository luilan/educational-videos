# Test the lesson

Should an agent trust a lesson from one case, or test it first? (The Frontier, episode 24; Claude Haiku 5.5, 22 December 2026.) The idea
comes from EviMem (arXiv 2612.27408), which tests the lessons of a diagnostic agent on other simulated patients before it may use them. This is
a small, artificial version, not a reproduction of that system.

- `lessons.py`: 12 made-up repair shops. A machine has five signs and one of three broken parts. In every shop, one sign really tells you
  the part, in 85% of the cases. We build 15 lessons per shop, one for each sign value, each from a single case, and test each of them on 8 other
  cases. Then the agent repairs 20 new machines per shop with different notes.
- `count.py` → `counts.txt`, `results.json`. We know the broken part, so no model has to judge.
- `12-claude-haiku-5-5.json`: all shops, lessons, tests and answers.

```
python lessons.py 12 && python count.py 12-claude-haiku-5-5.json
```

| Notes for the 240 new repairs | Lessons (of 180) | of those, the real rule | Right |
|---|---|---|---|
| none | 0 | – | 85 (35%) |
| all lessons | 180 | 29 | 110 (46%) |
| passed 2 tests (both right) | 34 | 20 | 131 (55%) |
| passed 8 tests (at least 6 right) | 27 | 26 | 180 (75%) |
| as many as in the row above, drawn at random | 27 | 4 | 85 (35%) |
| no lessons, but the 48 test cases of the shop | 0 | – | 196 (82%) |
| knowing the real rule (calculated, no model) | – | – | 209 (87%) |

Notes:

- The pass marks were fixed before this run. A pilot with 2 shops had another design: Claude chose the sign for each lesson and nearly always
  chose the smell, and a lesson passed if it helped more often than it harmed, which let many useless lessons through. So we now build the lessons,
  and use a stricter mark. The pilot isn't part of the numbers.
- In 7 of the 36 cases where a real rule could be learned, the single case happened to show another part. That lesson is then missing, and no
  test can bring it back. That is one reason why the 48 cases did better than the tested lessons.
- With only 15 lessons and 48 short cases, everything fits in the prompt. With thousands of cases, it doesn't.
- One small model, one kind of task, and signs that don't act together.
