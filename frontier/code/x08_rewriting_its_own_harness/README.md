# The Frontier, episode 8 · Rewriting Its Own Harness

The other lever of self-improvement: keep the weights frozen and let the model rewrite the harness around it (cf.
the Darwin Gödel Machine, arXiv 2505.22954, May 2025, where a coding agent "iteratively modifies its own code":
SWE-bench 20.0% → 50.0%).

Qwen3.5-0.8B, adding three 3-digit numbers (48 practice, 200 held-out problems). The harness is four settings:
`instructions` (text before each question), `scratchpad` (write working, then the last number is read; or just the
number), `max_tokens` (8–400), `votes` (1–5 samples, majority vote). Each round the model reads its harness, score
and up to 12 wrong answers and writes 3 new harnesses as JSON; the best is kept if the practice score rises. 20
rounds. Baseline: random harnesses from the same space, instructions drawn from a fixed menu of plausible ones
(`RANDOM_INSTRUCTIONS`), votes fixed at 1 (a first random run with up to 5 votes and 400-token scratchpads spent over
2 hours on round 1 and was stopped: `log_random_aborted.txt`).

The plan was to use the Agents series' coding harness; one pass of its evaluation suite with Qwen3 4B takes 2 h 47 min
on our CPU, too slow for a 20-round loop, so this episode uses this small answering harness instead.

```bash
pip install -r requirements.txt
python harness.py self 16      # ~8 h on a CPU → run_self.json
python harness.py random 16    # ~6.5 h → run_random.json
```

Results (2026-11-29/30):

| | Practice | Held-out | Generated tokens / problem (held-out) |
|---|---|---|---|
| Start (no instructions, just the number, 12 tokens) | 22.9% | 25.5% | 6 |
| Self, round 1 (new instructions) | 50.0% | 37.0% | 8 |
| Self, round 5 | 56.3% | 45.0% | 9 |
| Self, round 9 (scratchpad on, 100 tokens) | 93.8% | 89.0% | 42 |
| Self, round 15 | 97.9% | 95.0% | 312 |
| Self, round 16 (final) | 100% | 95.5% | 101 |
| Random, round 1 ("Think step by step.", scratchpad, 400 tokens) | 91.7% | 93.5% | 158 |
| Random, round 19 ("You are a careful calculator.", scratchpad, 400) | 93.8% | 96.0% | 187 |

- Self final harness: instructions "Be precise with arithmetic. When an answer is not exactly equal but the
  difference is small (within 10 or 20), round it. Do not show intermediate steps.", scratchpad on, 200 tokens, 1 vote.
- 52 of 60 self proposals were valid (one invalid reply was in Chinese). Scratchpads with 10- or 32-token budgets
  scored 0%; proposals with several votes never beat the kept harness.
- Random search over a human-written menu matched the model (96.0% vs 95.5% held-out), at about twice the tokens.
