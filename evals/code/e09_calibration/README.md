# Evaluating LLMs, Hands-On, episode 9 · Calibration

Qwen2.5-0.5B-Instruct. **Arithmetic**: episode 1's 200 problems and 200 fresh ones from the same templates (seed 1),
three solved examples, greedy; confidence = the probability of the answer it wrote (product of its digit tokens'
probabilities, from the raw logits). Then a second turn asks "How sure are you that your answer is correct? Reply with a
number from 0 to 100.": the stated confidence. **Capitals**: episode 5's 107 four-option questions in all 4 orders;
confidence = the probability of the chosen letter among A–D. ECE = expected calibration error over 10 bins.
Temperature scaling: one temperature T fitted on a random half of the answers, applied to the other half.

```bash
pip install -r requirements.txt
python calib.py 12      # ~20 min on a CPU → calib.json
```

Results (2026-12-03):

| | Right | Average confidence | ECE | T | ECE on held-out half: before → after |
|---|---|---|---|---|---|
| capitals | 97.0% | 97.8% | 1.5 points | 1.10 | 2.4 → 1.5 |
| arithmetic | 61.8% | 73.5% | 11.9 points | 1.40 | 11.5 → 3.6 |
| arithmetic, stated | | 97.5% | 35.8 points | | |

Arithmetic reliability table:

| Confidence bin | Answers | Average confidence | Share right |
|---|---|---|---|
| 0–10% | 10 | 7.0% | 10.0% |
| 10–20% | 22 | 15.0% | 9.1% |
| 20–30% | 20 | 26.0% | 15.0% |
| 30–40% | 22 | 35.6% | 9.1% |
| 40–50% | 25 | 45.4% | 44.0% |
| 50–60% | 30 | 53.6% | 33.3% |
| 60–70% | 29 | 64.8% | 41.4% |
| 70–80% | 23 | 75.2% | 30.4% |
| 80–90% | 20 | 84.6% | 60.0% |
| 90–100% | 199 | 98.9% | 94.0% |

- Token confidence separates right (average 89.4%) from wrong answers (48.0%), but is too high
  overall.
- Stated confidence is always one of 80, 95, 98, 99: 97.7 on average when right, 97.3 when
  wrong.
