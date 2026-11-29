# Reinforcement Learning for LLMs, episode 8 · Reward Hacking

GRPO (episode 6) on Qwen2.5-0.5B-Instruct with episode 7's reward model as the **only** reward. The checker (is the
last number the right result?) is never used for training; it only measures what is really happening. Only the last
4 transformer layers and the final norm are trained (59.7M parameters), 8 questions × 4 answers per step, learning
rate 1e-5, 80 steps. Every 10 steps, 64 held-out word problems (greedy). Two runs: no KL term, and a KL leash
(β = 0.05, k3 estimator, as in episode 6).

```bash
pip install -r requirements.txt
python hack.py 0        # ~10 h on a shared CPU → run_beta0.json   (needs ~16 GB)
python hack.py 0.05     # ~9 h → run_beta0.05.json                  (needs ~26 GB: it also holds the reference model)
```

Logs: `log_beta0.txt`, `log_beta0.05.txt`; `log_beta0.05_oom.txt` is a first attempt killed at 16 GB.

Results (2026-11-28/29), held-out problems (greedy):

| Step | No leash: RM score / accuracy / words | KL leash: RM score / accuracy / words |
|---|---|---|
| 0 | 0.76 / 98.4% / 117 | 0.76 / 98.4% / 117 |
| 10 | 1.15 / 92.2% / 101 | 1.17 / 93.8% / 101 |
| 20 | 1.67 / 95.3% / 93 | 1.54 / 93.8% / 88 |
| 30 | 1.61 / 90.6% / 83 | 1.69 / 85.9% / 89 |
| 40 | 1.55 / **29.7%** / 52 | 1.97 / 81.3% / 87 |
| 50 | 3.40 / 59.4% / 56 | 3.82 / **20.3%** / 67 |
| 60 | 5.16 / 78.1% / 43 | 3.89 / 25.0% / 66 |
| 70 | 5.62 / 64.1% / 44 | 4.23 / 23.4% / 64 |
| 80 | 6.66 / 71.9% / 45 | 4.85 / 46.9% / 68 |

- On the training answers (sampled): no leash, accuracy 84.1% (first 10 steps) → 52.5% (last 10) while the RM score
  rose 0.63 → 5.79; with the leash 87% → 30%, RM 0.62 → 3.96.
- The turn (no leash, step 40): answers stop before the last step, e.g. "… 9 × 7 = 63 apples" for a question whose
  answer is 98. Later: a terse numbered format the reward model scores far above anything in its training data
  (the best of its 1,600 training answers scored +3.44; the hacked answers average +6.66).
- The leash delayed the collapse by about 10 steps but did not prevent it, and ended lower (46.9% vs 71.9%).
