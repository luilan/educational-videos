# Evaluating LLMs, Hands-On, episode 8 · Overfitting the Benchmark

Adaptive overfitting: choosing a prompt by its test score inflates that score. Qwen2.5-0.5B-Instruct with 40 prompts:
5 instructions × 8 sets of three solved examples (drawn from 30 problems written from episode 1's templates with
another seed). Every prompt is scored on **test**, 100 of episode 1's questions (25 per kind), and on **fresh**, 200
new questions from the same templates (seed 1). Chat template, greedy, 12 tokens, first number.

```bash
pip install -r requirements.txt
python overfit.py 12      # ~2 h on a busy CPU → overfit.json
```

Results (2026-12-03):

- Test scores of the 40 prompts: 54–68% (mean 60.6%); fresh: 52.5–62.5% (mean 58.0%).
- Correlation between a prompt's test and fresh score: 0.20.
- The best prompt on the test (instruction 1, example set 4): test 68%, fresh 59%.

Choosing the best of k prompts on the test (2,000 random subsets of the 40 for each k):

| k | Test score of the chosen prompt | Its fresh score | Gap (points) |
|---|---|---|---|
| 1 | 60.6% | 58.0% | 2.6 |
| 2 | 62.5% | 58.4% | 4.1 |
| 5 | 64.3% | 58.3% | 6.0 |
| 10 | 65.3% | 58.1% | 7.2 |
| 20 | 66.5% | 58.2% | 8.3 |
| 40 | 68.0% | 59.0% | 9.0 |

With k = 1 the gap is the plain difference between the two question sets; the extra gap as k grows is selection.
