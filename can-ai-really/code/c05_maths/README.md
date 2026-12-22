# Can AI Really Do Maths? — our tests

Run on 21 Dec 2026. Everything quoted in the episode comes from these files.

| File | What it is |
|---|---|
| `questions.py` | 140 multiplications (2 to 10 digits, 20 of each size) and 30 shopping lists to add up (10, 30 and 60 prices) |
| `ask_claude.py` → `haiku.json`, `haiku_tool.json`, `sonnet.json` | Claude Haiku 5.5 without and with a calculator (it may run Python), and Claude Sonnet 5.5 without |
| `ask_claude.py long` → `long.json` | Haiku on 15-digit and 20-digit multiplications, without and with a calculator |
| `small_model.py` → `small.json` | Qwen3-4B, an open model, answering at once ("in its head") or step by step ("on paper") |
| `score.py` → `scores.json`, `run_scores.txt` | The counts, and how much text the model wrote per question |

**Small open model (Qwen3-4B), right out of 20**

| Digits | At once | Step by step |
|---|---|---|
| 2 | 20 | |
| 3 | 10 | |
| 4 | 1 | 17 |
| 5 | 0 | |
| 6 | 0 | |

**Claude**

| | Right |
|---|---|
| Haiku, no calculator, 2 to 10 digits and shopping lists | 170 of 170 |
| Haiku, calculator, same questions | 170 of 170 |
| Sonnet, no calculator, same questions | 170 of 170 |
| Haiku, no calculator, 15 digits / 20 digits | 9 of 10 / 10 of 10 |
| Haiku, calculator, 15 digits / 20 digits | 10 of 10 / 10 of 10 |

**What to keep in mind**
- Claude has no "at once" row because we couldn't make it answer at once. It works things out in hidden text before it
  replies, and even with that turned down it still did so on nearly every long sum. The amount it writes grows with the
  sum: about 44 tokens (pieces of words) for 2 digits, 1,266 for 10 and 4,821 for 20. With a calculator it writes about 140.
- "At once" means the small model may only write digits. Without that limit it often stops halfway and starts working.
- Of the small model's three step-by-step mistakes, one is a reply that ran out of room (700 tokens).
- These are plain sums. A calculator doesn't help when the model picks the wrong sum to do.
