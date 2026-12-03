# Evaluating LLMs, Hands-On, episode 12 · Pass at k

pass@k (Chen et al., "Evaluating Large Language Models Trained on Code", 2021): the chance that at least one of k
samples passes the unit tests. Qwen2.5-0.5B-Instruct completes 30 small Python functions written for this series
(`tasks.py`; every test checked against a reference solution with `check_tasks.py`): one greedy answer and n = 20
samples per task at temperatures 0.2, 0.8 and 1.2. Each answer runs with its tests in a separate Python process
(isolated mode, 2 s CPU, 512 MB, 5 s, empty directory).

```bash
pip install -r requirements.txt
python check_tasks.py     # the tests are right
python passk.py 12        # ~3 h on a busy CPU → passk.json
```

Results (2026-12-03). Greedy: 53.3% of tasks.

pass@k, unbiased estimator 1 − C(n−c, k)/C(n, k), with the naive 1 − (1 − c/n)^k in brackets, and the 5th–95th
percentile of pass@1 measured from a single sample per task (1,000 draws):

| Temperature | k = 1 | 2 | 5 | 10 | 20 | One-sample pass@1 |
|---|---|---|---|---|---|---|
| 0.2 | 56.8% (56.8%) | 67.1% (66.6%) | 76.9% (75.9%) | 83.9% (81.6%) | 90.0% (86.3%) | 47–67% |
| 0.8 | 41.0% (41.0%) | 59.1% (58.2%) | 78.3% (76.4%) | 85.9% (83.9%) | 90.0% (87.4%) | 30–53% |
| 1.2 | 9.5% (9.5%) | 17.1% (16.7%) | 33.5% (31.2%) | 50.1% (44.4%) | 66.7% (56.1%) | 3–17% |

Per task (greedy passes; passing samples of 20 at each temperature):

| Task | Greedy | T 0.2 | T 0.8 | T 1.2 |
|---|---|---|---|---|
| add_digits | yes | 13 | 8 | 1 |
| count_vowels | yes | 14 | 12 | 1 |
| reverse_words | yes | 17 | 10 | 3 |
| is_palindrome | yes | 18 | 15 | 4 |
| second_largest | no | 2 | 1 | 0 |
| count_words | yes | 20 | 13 | 6 |
| fizz | no | 0 | 5 | 0 |
| is_prime | no | 15 | 12 | 1 |
| running_sum | no | 1 | 5 | 1 |
| dedupe | no | 13 | 7 | 1 |
| capitalize_words | no | 0 | 0 | 0 |
| gcd | yes | 20 | 16 | 5 |
| flatten | yes | 18 | 8 | 4 |
| count_char | yes | 19 | 18 | 11 |
| max_gap | no | 2 | 3 | 0 |
| to_binary | yes | 18 | 12 | 2 |
| middle | no | 10 | 4 | 0 |
| only_even | yes | 20 | 15 | 3 |
| caesar | yes | 18 | 6 | 0 |
| digits_desc | no | 1 | 0 | 0 |
| vowel_first | yes | 16 | 8 | 0 |
| triangle_type | no | 6 | 6 | 2 |
| pairs_sum | no | 3 | 4 | 0 |
| longest_word | no | 5 | 1 | 1 |
| clamp | yes | 20 | 16 | 3 |
| rle | no | 0 | 0 | 0 |
| is_sorted | yes | 20 | 11 | 2 |
| count_upper | yes | 20 | 15 | 3 |
| nth_fib | no | 2 | 7 | 1 |
| anagram | yes | 10 | 8 | 2 |

- The best temperature depends on k: 0.2 for k = 1, 0.8 from k = 5 on.
- The naive estimator is low (Jensen's inequality), most at high temperature and large k (pass@10 at 1.2: 44.4% vs 50.1%).
