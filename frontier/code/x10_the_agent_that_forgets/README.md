# The Frontier, episode 10 · The Agent That Forgets

Arc 2 builds one agent and upgrades its memory episode by episode, scoring every version on the same benchmark.

- `memory_bench.py`: a made-up world of 10 units in a chain (glorp → glorb → blem → …, with look-alike names), each
  neighbouring pair with a conversion rate (2–6). A stream of 240 questions ("How many blems is 7 glorps?"); after
  each answer the agent is told the right answer and the rule ("1 glorp = 5 blems"). Rules can only be known from that
  feedback. At task 120 three rates change. Scores by kind: **retention** (a rule seen before, 146 tasks),
  **adaptation** (a changed rule after the change, 36), **transfer** (two neighbouring rules chained, 49), and
  **first** (a rule never seen, 9: the floor).
- `agent.py`: Qwen2.5-0.5B-Instruct answers each question with whatever its memory recalls placed before the
  question. Memories here: none; the last 5 or 20 feedback lines (the context window as the only memory); every line
  up to a 1,500-token cap; and an oracle that is handed exactly the rules the question needs (an upper bound).

```bash
pip install -r requirements.txt
python memory_bench.py     # prints the world and a few tasks
python run_x10.py 6        # ~2 h on a shared CPU → results.json, run_log.txt
```

Results (2026-12-02):

| Memory | Retention | Adaptation | Transfer | Overall | Prompt tokens (mean) |
|---|---|---|---|---|---|
| none | 11.0% | 0.0% | 0.0% | 7.1% | 44 |
| last 5 lines | 27.4% | 27.8% | 4.1% | 22.5% | 205 |
| last 20 lines | 24.0% | 25.0% | 6.1% | 20.4% | 644 |
| everything (1,500-token cap) | 34.9% | 25.0% | 8.2% | 27.5% | 1,373 |
| oracle (the exact rules) | 91.1% | 100% | 6.1% | 75.0% | 63 |

- Accuracy falls as rules pile up: the 5-line window scores 38% on the first 40 tasks and 17% on the last 40.
- Stale memory: task 123, "How many crints is 3 blens?" (new rate 3, right answer 9): the 5-line window and the long
  context both answer 12, the old rate.
- Transfer is a reasoning test for this model: even handed both rules, it chains them only 6% of the time ("How
  many crinths is 6 blens?" right 72, oracle answer 24: one step).
