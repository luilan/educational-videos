# Evaluating LLMs, Hands-On, episode 7 · Easy, Hard, and Useless Questions

Which of the 200 questions tell setups apart? Every saved run of episodes 1, 3 and 4 is a setup (a model and a way of
prompting it): 37 runs, of which 25 score at least 5% and are used. The runs' outputs are copied here
(`outputs_e01.json`, `formats_e03.json`, `base_outputs_e04.json`).

```bash
python items.py      # seconds → items.json
```

- **Difficulty** of a question: the share of setups that get it right. **Discrimination**: the correlation between
  getting it right and the setup's score on the other 199 questions (item-rest correlation, classical test theory).

Results (2026-12-03):

- 9 questions every setup gets right; 46 at least 90% of setups get right; 12 at most 10% get right;
  none that every setup gets wrong; 1 with negative discrimination.

| Kind | Average difficulty (share right) | Average discrimination |
|---|---|---|
| one step | 77.1% | 0.64 |
| times | 90.1% | 0.37 |
| two steps | 15.4% | 0.64 |
| distractor | 34.8% | 0.49 |

Smaller benchmarks, judged by the Spearman correlation of setup scores with the full 200 questions:

| Subset | Chosen and judged on all 25 setups | Chosen on episode 3's 14 setups, judged on the other 11 |
|---|---|---|
| drop questions ≥ 90% or ≤ 10% right (142 left; held out: 76) | 1.000 | 0.998 |
| the 50 most discriminating | 0.831 | 0.678 |
| the 12–13 most discriminating of each kind (50) | 0.976 | 1.000 |
| random 50 (1,000 draws: mean, 5th–95th percentile) | 0.938 (0.863–0.983) | 0.968 (0.899–1.000) |

The 50 most discriminating questions are 28 two-step problems, 16 one-step, 6 distractors and 0
multiplications: they measure something narrower than the full benchmark, and rank setups worse than random questions.
