# The Frontier, episode 19 · Strategies That Rise and Fall

When a model trains on its own answers, the style of its answers changes too. Lu, Wang and Han, "Minimalist Recursive
Self-Improvement" (arXiv 2612.07676, 4 Dec 2026, v2 9 Dec), track code writing during RL self-training of
Qwen2.5-Math-1.5B. `strategies.py` does the same kind of tracking for our episode-17 self-training run: which answer
styles the model produced each round, and how accurate each style was on the same problems.

```bash
python strategies.py     # seconds; reads ../x17_does_self_improvement_compound/samples_round*.jsonl
```

Results (`run_2026-12-17.txt`). Round r's samples were written by the model after round r−1 (4 per training problem,
temperature 0.8, 240 problems):

| samples by | correct | mean length | short (<60 chars) | LaTeX | "Step"/"First," | bold | same problems: short vs long |
|---|---|---|---|---|---|---|---|
| base model | 29.5% | 118 | 49.2% | 11.1% | 9.3% | 1.8% | 19.5% vs 38.4% (142 problems) |
| after round 1 | 57.6% | 191 | 18.6% | 35.1% | 27.1% | 4.2% | 59.3% vs 67.8% (86) |
| after round 2 | 71.0% | 214 | 8.0% | 43.6% | 22.4% | 18.6% | 85.7% vs 71.1% (49) |

Early on, long answers were right about twice as often as short ones on the same problems, so the correctness filter
filled the training data with them and the style spread. By round 3 short answers were at least as accurate (on few
problems, so noisy) but had almost disappeared.

Paper numbers shown in the episode (from the arXiv HTML, v2): Unified Audit accuracy 31.08% at the start → 67.78% for
MinRSI at round 15; answers with a Python code block 40.27% → peak 85.53%–89.63% around rounds 5–6 (three seeds), then
down 19.26–29.16 points while accuracy kept rising; in the single-seed tool-integrated extension, round 16 → 17: tool use
89.19% → 94.95%, tool-on accuracy 73.03% → 67.67% ("an empirical late-stage stability boundary").
