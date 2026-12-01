# Reinforcement Learning for LLMs, episode 10 · Partial Credit: Process vs Outcome

Episode 9's setup (GRPO on Qwen2.5-0.5B-Instruct, top 4 layers, 8 questions × 4 answers, 60 steps, the same hard
problems), with two checkable rewards. Every problem is a·b − c + d·e, so each answer has three checkable steps:
step 1 = a·b (two numbers from 23 to 99), step 2 = a·b − c, step 3 = d·e (two numbers from 13 to 49).

- **outcome**: 1 if the final number is right, else 0 (episode 9's checker, re-run with step-level logging);
- **process**: 0.5 for the right final number + 1/6 for each intermediate result that appears correctly.

```bash
pip install -r requirements.txt
python train.py outcome     # ~6.3 h on a CPU → run_outcome.json (and final_outcome.pt, the trained layers, not committed)
python train.py process     # ~6.1 h → run_process.json
```

Results (2026-11-30/12-01), 64 held-out problems (greedy), share right:

| Step | Outcome: step 1 / 2 / 3 / final | Process: step 1 / 2 / 3 / final |
|---|---|---|
| 0 | 41 / 31 / 58 / 20% | 41 / 31 / 58 / 20% |
| 10 | 44 / 33 / 67 / 23% | 41 / 30 / 75 / 9% |
| 20 | 41 / 27 / 78 / 23% | 38 / 31 / 88 / 27% |
| 30 | 41 / 31 / 77 / 23% | 34 / 25 / 84 / 25% |
| 40 | 38 / 30 / 83 / 19% | 34 / 20 / 80 / 14% |
| 50 | 31 / 27 / 69 / 17% | 33 / 25 / 84 / 17% |
| 60 | 30 / 17 / 56 / **6%** | 34 / 25 / 81 / **19%** |

- Groups whose 4 answers all got the same reward (no signal), first / middle / last 10 steps: outcome 56% / 64% /
  69%; process 9% / 24% / 39%.
- Training answers, last 10 steps: outcome final 14.7%, step 3 57.5%; process final 23.7%, step 3 73.4%.
- Step 1 (the larger multiplication) got worse under both rewards.
- Episode 9's checker run (same outcome setup) ended at 28%; this one at 6%: with 64 problems and this budget,
  single runs differ a lot.
