# Can AI Really Understand? — our tests

Run on 21 Dec 2026. Everything quoted in the episode comes from these files.

| File | What it is |
|---|---|
| `problems.py` | 100 made-up word problems, each in four versions with the same answer: original, reworded, Spanish, and with one useless detail |
| `small_model.py` → `small.json` | All 400 on Qwen2.5-0.5B-Instruct, a small open model, on a CPU |
| `ask_claude.py` → `claude.json` | The first 40 problems, all four versions, on Claude Haiku 5.5 |
| `kiwi.py` → `kiwi.json` | The kiwi question from Apple's study (arXiv 2410.05229), five times on Claude Haiku 5.5 |
| `score.py` → `scores.json`, `run_scores.txt` | The scoring used in the episode |

| Right answers | Original | Spanish | Reworded | Useless detail |
|---|---|---|---|---|
| Small model, of 100 | 78 | 78 | 10 | 6 |
| Claude Haiku 5.5, of 40 | 40 | 40 | 40 | 40 |

With the useless detail, 51 of the small model's 100 answers are exactly what you get by taking the smaller items away.

**What to keep in mind**
- It is one small model from 2024, one kind of problem and one new wording. The reworded version also changes the order
  of the numbers, so it is harder than a simple change of words.
- The two 78s are not the same 78 problems: 20 were right only in English and 20 only in Spanish.
- **Our first scoring was wrong.** It took the last number in each reply, so a reply ending "the 4 smaller candles don't
  change the answer" counted as 4. That gave Claude 31 of 40 with the useless detail. We read the nine "mistakes": all
  were right answers. `score.py` reads the answer the reply actually states. The small model's scores did not change.
- The kiwi question has been public since 2024, so a model may have seen it in training. Our own problems were made up
  for this test.
