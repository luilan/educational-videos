# Evaluating LLMs, Hands-On, episode 4 · Scoring the Answer

The same answers, scored six ways. 800 answers to episode 1's 200 problems: episode 1's saved outputs (direct greedy,
step by step greedy, step by step sampled at temperature 0.7; `outputs.json`) and the base model Qwen2.5-0.5B's
plain-text answers, which keep writing after the answer (`base_outputs.py`).

```bash
pip install -r requirements.txt
python base_outputs.py 4   # ~5 min on a CPU → base_outputs.json
python scoring.py          # ~10 min (Claude calls, about $0.04) → scoring.json, graded.json, disagreements.json
```

Scorers: **exact** (the output is the number), **normalised** (after removing spaces, commas, "$", a final period),
**first** / **last number** (regex), **answer is** (the number after "answer is", a common harness pattern), and a
**model grader**: Claude (haiku, claude CLI, no tools) sees question, reference and response, 20 at a time, and returns
the final answer the response commits to and whether it is correct. The whole grading is run twice.

Results (2026-12-03):

| Answers | exact | normalised | first number | last number | answer is | grader |
|---|---|---|---|---|---|---|
| direct · greedy · 256 tokens | 30.0% | 30.0% | 31.5% | 35.0% | 0.0% | 35.0% |
| steps · greedy · 256 tokens | 0.0% | 0.0% | 0.0% | 97.0% | 0.0% | 97.0% |
| steps · sample T=0.7 · 256 tokens | 0.0% | 0.0% | 0.0% | 94.0% | 0.0% | 93.5% |
| base · plain · 64 tokens | 0.0% | 0.0% | 0.5% | 26.0% | 85.5% | 92.5% |

- Exact match misses 10 right short answers written as sentences ("Hiro has 92 marbles now.").
- On the base model's answers, "answer is" and the grader disagree on 14; all were read by hand (`reading.json`): in every
  one the right number is in the working and the output stops before or in the middle of "The answer is" (cut off by
  the 64-token limit; 3 times "The answer is 9" for 92). The grader matches a careful reading; the pattern does not.
- On step-by-step sampled answers the last number and the grader disagree once: an output cut off before `\boxed{}`,
  where the regex takes a number from the working.
- Grading a second time changed 3 of 800 verdicts, all three answers cut off in the middle of the number.
- Cost of both grading runs: $0.037.
