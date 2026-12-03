# Evaluating LLMs, Hands-On, episode 3 · The Prompt Changes the Score

Format sensitivity (Sclar et al., "Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design",
2023). Two models of the same size, Qwen2.5-0.5B-Instruct and the base model Qwen2.5-0.5B, answer episode 1's 200
problems (`bench.json`) in 12 formats: labels Q:/A:, Question:/Answer: or Problem:/Solution:; no examples or three
solved examples; the chat template or plain text. Greedy, at most 12 new tokens, scored by the first number.

```bash
pip install -r requirements.txt
python formats.py 12      # threads; ~25 min on a CPU → formats.json
python analyze.py         # seconds → analysis.json (McNemar tests and bootstrap over questions, as in episode 2)
```

Results (2026-12-03):

| Format | Instruct | Base |
|---|---|---|
| chat · 0 examples · Q:/A: | 0.5% | 0.5% |
| chat · 0 examples · Question:/Answer: | 0.5% | 0.5% |
| chat · 0 examples · Problem:/Solution: | 0.0% | 0.5% |
| chat · 3 examples · Q:/A: | 53.5% | 54.5% |
| chat · 3 examples · Question:/Answer: | 53.5% | 51.0% |
| chat · 3 examples · Problem:/Solution: | 57.5% | 51.5% |
| plain · 0 examples · Q:/A: | 31.0% | 6.5% |
| plain · 0 examples · Question:/Answer: | 1.0% | 0.5% |
| plain · 0 examples · Problem:/Solution: | 0.0% | 0.5% |
| plain · 3 examples · Q:/A: | 60.0% | 58.0% |
| plain · 3 examples · Question:/Answer: | 59.5% | 55.5% |
| plain · 3 examples · Problem:/Solution: | 58.0% | 56.0% |

- Spread over the 12 formats: instruct 0.0–60.0%, base 0.5–58.0%;
  with examples: instruct 53.5–60.0%, base 51.0–58.0%.
- Without examples the label decides whether the model answers at once or starts explaining (and runs out of tokens):
  plain Q:/A: 31.0% vs plain Question:/Answer: 1.0% (right only with Q:/A: 60, only with
  Question:/Answer: 0).
- Pre-specified comparisons, bootstrap over the 200 questions (each question keeps all its formats):
  - plain text vs chat template (formats with examples, averaged over the three labels): instruct +4.3 points
    (95% +0.8 to +8.0), base +4.2 (+1.0 to +7.7): real for both.
  - instruct vs base (averaged over the six formats with examples): +2.6 points (95% -0.4 to +5.5): not established.
- Comparisons chosen after looking are not evidence: the best vs worst format of each model (instruct 18 vs 5
  questions, McNemar p = 0.011) is the largest of 15 possible pairs, and the one per-format model
  difference with p < 0.05 below is one of six tests.

Instruct vs base, formats with examples (questions only one model got right; exact McNemar p):

| Format | Instruct | Base | Only instruct / only base | p |
|---|---|---|---|---|
| chat · 3 examples · Q:/A: | 53.5% | 54.5% | 12 / 14 | 0.845 |
| chat · 3 examples · Question:/Answer: | 53.5% | 51.0% | 15 / 10 | 0.424 |
| chat · 3 examples · Problem:/Solution: | 57.5% | 51.5% | 17 / 5 | 0.017 |
| plain · 3 examples · Q:/A: | 60.0% | 58.0% | 9 / 5 | 0.424 |
| plain · 3 examples · Question:/Answer: | 59.5% | 55.5% | 12 / 4 | 0.077 |
| plain · 3 examples · Problem:/Solution: | 58.0% | 56.0% | 10 / 6 | 0.454 |
