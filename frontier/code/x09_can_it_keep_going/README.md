# The Frontier, episode 9 · Can It Keep Going?

Episode 8's harness-rewriting loop, run longer on a task with more headroom: multiplying a 3-digit by a 2-digit
number (Qwen3.5-0.8B, weights frozen). 48 practice and 100 held-out problems. Every round logs its wall time and the
tokens it generated (writing the proposals and testing them).

```bash
pip install -r requirements.txt
python base_test.py            # bare harness 10.4%; "Think step by step." + 400-token scratchpad 47.9% (base_test_log.txt)
python harness.py self 16      # 25 rounds planned → run_self.json (we stopped it during round 21, see below)
```

Results (2026-12-01):

| Rounds | What happened | Wall time | Tokens generated |
|---|---|---|---|
| start | bare harness: practice 10.4%, held-out 18%, 8 tokens per answer | | |
| 1 | kept: instructions that copy its own task description ("Rewrite your harness parameters to improve your multiplication solving performance…"), no scratchpad, 100 tokens: practice 64.6%, held-out 66%, 15 tokens per answer | 5 min | 1,434 |
| 2–15 | nothing kept | 6.8 h | 230,905 |
| 16 | kept: "You are a multiplication solver…", scratchpad, 400 tokens, 5 votes: practice 89.6%, held-out 88%, 1,443 tokens per answer | 4.1 h | 76,051 |
| 17–20 | nothing kept | 4.3 h | 211,453 |
| 21 | still running after more than 4 hours: stopped | | |

- 20 rounds took 15.2 hours and 519,843 generated tokens.
- 21 of the 49 valid proposals turned the scratchpad on; with 8–300 tokens they scored 0–29%; only 400 tokens with
  5 votes worked (83–90%). Episode 8's base test shows "Think step by step." with 400 tokens and 1 vote reaches 48%.
- The loop optimizes accuracy only: the round-16 harness costs about 96 times as many tokens per answer as round 1's.
