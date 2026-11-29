# Reinforcement Learning for LLMs, episode 9 · Verifiable Rewards

GRPO (episode 6) on Qwen2.5-0.5B-Instruct on harder three-step word problems (`hard_problems.py`: two 2-digit
multiplications, e.g. "A store has 54 boxes of 26 pens…"), with one of two rewards and the same budget:

- **checker**: 1 if the last number in the answer is the right result, else 0 (a program, so it cannot be fooled);
- **rm**: episode 7's reward model (trained on preferences over easier problems).

Everything else as in episode 8: top 4 layers trained, 8 questions × 4 answers per step, learning rate 1e-5, no KL,
60 steps, answers up to 320 tokens. Every 10 steps, 64 held-out problems (greedy).

```bash
pip install -r requirements.txt
python base_test.py          # the base model on 48 problems (greedy): 35% (base_test_log.txt)
python train.py checker      # ~7 h on a CPU → run_checker.json
python train.py rm           # ~7 h → run_rm.json
```

Results (2026-11-29), held-out problems:

| Step | Checker: accuracy / words | Reward model: accuracy / RM score / words |
|---|---|---|
| 0 | 20.3% / 149 | 20.3% / −0.55 / 149 |
| 10 | 29.7% / 162 | 14.1% / +0.34 / 140 |
| 20 | 26.6% / 174 | 15.6% / +1.42 / 137 |
| 30 | 29.7% / 197 | 14.1% / +1.70 / 131 |
| 40 | 23.4% / 196 | **1.6%** / +1.49 / 144 |
| 50 | 25.0% / 171 | 1.6% / +2.09 / 109 |
| 60 | 28.1% / 154 | 1.6% / +2.78 / 96 |

- Training answers (first 10 vs last 10 steps): checker 25.0% → 20.3% (noisy, no clear trend); reward model 16.6% →
  0.6%.
- Groups whose 4 answers all got the same reward (no learning signal): checker 61% of groups on average; reward
  model 0% (its scores always differ, so there is always a signal, often the wrong one).
- With 64 held-out problems one problem is 1.6 points; the checker run's +7.8 points is suggestive, not conclusive.
- Both final models still multiply 54 × 26 wrongly (1384 and 1364; right: 1404): the 0.5B model's arithmetic is the
  limit. Whether RL can teach new skills, or only make right answers it can already find more frequent, is episode 12.
