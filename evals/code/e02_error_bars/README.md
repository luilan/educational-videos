# Evaluating LLMs, Hands-On, episode 2 · Error Bars

A score on 200 questions is an estimate. Episode 1's saved outputs (`outputs.json`, `bench.json`), scored by the last
number in each output.

```bash
pip install -r requirements.txt
python seeds.py 12        # ~10 min on a CPU → seeds.json (one configuration, 10 sampling seeds)
python error_bars.py      # seconds → error_bars.json
```

Results (2026-12-03).

**Intervals** (n = 200; normal approximation p ± 1.96·√(p(1−p)/n), and 10,000 bootstrap resamples of the questions):

| Configuration (256 tokens) | Score | Standard error (points) | Normal 95% | Bootstrap 95% |
|---|---|---|---|---|
| direct · greedy · 256 tokens | 35.0% | 3.4 | 28.4–41.6% | 28.5–41.5% |
| direct · sample T=0.7 · 256 tokens | 33.5% | 3.3 | 27.0–40.0% | 27.0–40.0% |
| steps · greedy · 256 tokens | 97.0% | 1.2 | 94.6–99.4% | 94.5–99.0% |
| steps · sample T=0.7 · 256 tokens | 94.0% | 1.7 | 90.7–97.3% | 90.5–97.0% |
| 3-shot · greedy · 256 tokens | 62.0% | 3.4 | 55.3–68.7% | 55.5–68.5% |
| 3-shot · sample T=0.7 · 256 tokens | 59.5% | 3.5 | 52.7–66.3% | 52.5–66.5% |

**Comparisons** (difference in points; unpaired = as if the scores came from different questions; paired = bootstrap
over questions keeping both answers together; McNemar = exact test on the questions only one configuration got right):

| Pair | Difference | Unpaired 95% | Paired 95% | Only A / only B right | McNemar p |
|---|---|---|---|---|---|
| direct · greedy · 256 tokens vs direct · sample T=0.7 · 256 tokens | +1.5 | -7.8 to +10.8 | -3.5 to +6.5 | 14 / 11 | 0.69 |
| 3-shot · greedy · 256 tokens vs 3-shot · sample T=0.7 · 256 tokens | +2.5 | -7.1 to +12.1 | -1.5 to +6.5 | 11 / 6 | 0.332 |
| steps · greedy · 256 tokens vs steps · sample T=0.7 · 256 tokens | +3.0 | -1.1 to +7.1 | -0.5 to +6.5 | 9 / 3 | 0.146 |
| direct · greedy · 256 tokens vs 3-shot · greedy · 256 tokens | -27.0 | -36.4 to -17.6 | -34.0 to -20.5 | 5 / 59 | 9e-13 |

**Seeds** (direct · sample T=0.7 · 24 tokens, 10 seeds): 29.5, 33.5, 33.0, 35.0, 32.5, 34.5, 32.0, 29.0, 31.5, 33.5% — from 29.0% to
35.0%, standard deviation 2.0 points.

**Questions needed** for a 95% interval of ± h points at p = 62%: ±10: 91; ±5: 363; ±3: 1,006;
±2: 2,263; ±1: 9,051.

**Wrong order**: treating our 200 questions as the population, how often a benchmark of n questions drawn from it ranks
3-shot greedy below 3-shot sampled (2.5 points apart), 4,000 draws each:
n = 25: 21.1% (ties 26.4%), n = 50: 19.0% (ties 17.0%), n = 100: 14.0% (ties 9.7%), n = 200: 8.8% (ties 4.8%), n = 400: 3.7% (ties 1.4%), n = 800: 0.8% (ties 0.3%).
