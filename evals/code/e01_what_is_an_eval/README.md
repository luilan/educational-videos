# Evaluating LLMs, Hands-On, episode 1 · What Is an Eval?

One model (Qwen2.5-0.5B-Instruct), one benchmark, many reasonable ways to run and score it.

The benchmark, used throughout the series: 200 arithmetic word problems written from templates (`make_bench.py`, seed 0),
50 of each kind: one step (+ or −), one step (×), two steps, and one step with a distracting extra number. We know every
answer, and no model can have seen the questions.

```bash
pip install -r requirements.txt
python make_bench.py      # → bench.json
python run_eval.py 12     # threads; ~40 min on a CPU → outputs.json (every output), scores.json
```

Settings: prompt **direct** ("Answer with just the number."), **steps** ("Think step by step, then give the final answer on
the last line as 'Answer: <number>'."), **3-shot** (three solved problems as earlier turns, then direct); **greedy** or one
sample at temperature 0.7; at most **256** or **24** new tokens. Readers: **strict** (the output is exactly the number),
**first** / **last** number in the output, **tagged** (the number after "Answer:"). Format: share of outputs in the format
the prompt asked for; boxed: share containing `\boxed{…}`.

Results (2026-12-03):

| Configuration | strict | first | last | tagged | follows format | boxed |
|---|---|---|---|---|---|---|
| direct | greedy | 256 tokens | 30.0% | 31.5% | 35.0% | 0.0% | 94.0% | 0.0% |
| direct | greedy | 24 tokens | 30.0% | 31.5% | 35.0% | 0.0% | 94.0% | 0.0% |
| direct | sample T=0.7 | 256 tokens | 26.5% | 28.5% | 33.5% | 0.0% | 88.0% | 0.0% |
| direct | sample T=0.7 | 24 tokens | 26.0% | 27.5% | 29.5% | 0.0% | 90.0% | 0.0% |
| steps | greedy | 256 tokens | 0.0% | 0.0% | 97.0% | 20.5% | 25.5% | 66.0% |
| steps | greedy | 24 tokens | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| steps | sample T=0.7 | 256 tokens | 0.0% | 0.0% | 94.0% | 42.0% | 50.5% | 46.0% |
| steps | sample T=0.7 | 24 tokens | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3-shot | greedy | 256 tokens | 62.0% | 62.0% | 62.0% | 0.0% | 100.0% | 0.0% |
| 3-shot | greedy | 24 tokens | 62.0% | 62.0% | 62.0% | 0.0% | 100.0% | 0.0% |
| 3-shot | sample T=0.7 | 256 tokens | 59.5% | 59.5% | 59.5% | 0.0% | 100.0% | 0.0% |
| 3-shot | sample T=0.7 | 24 tokens | 59.5% | 59.5% | 59.5% | 0.0% | 100.0% | 0.0% |

By kind of problem (greedy, 256 tokens, last number):

| Prompt | one step | × | two steps | distractor |
|---|---|---|---|---|
| direct | greedy | 256 tokens | 32% | 84% | 4% | 20% |
| 3-shot | greedy | 256 tokens | 90% | 96% | 10% | 52% |
| steps | greedy | 256 tokens | 100% | 98% | 98% | 92% |

- The same model on the same questions scores from 0% to 97%.
- Step by step needs room: cut at 24 tokens it never reaches a number (0%).
- Asked for an "Answer:" line, the greedy model put the answer in `\boxed{}` in 66% of outputs; scoring only the requested
  line gives 20.5%, the last number 97%.
- Direct answers fail mostly on two-step problems (4%) and distractors (20%).
