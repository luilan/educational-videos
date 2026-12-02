# Reinforcement Learning for LLMs, episode 11 · Learning to Think Longer

Does RL teach a model to spend more tokens when that makes it right? Qwen2.5-0.5B-Instruct answers episode 7's word
problems with the instruction "Answer in one short sentence." appended to every question: told to be brief it is right
16% of the time; explaining step by step it is right ~91% of the time (episode 7's data: short 16.5% at 18 words, long
90.8% at 113 words). GRPO (episode 6) with a checker reward, nothing about length: top 4 layers, 8 questions × 4
answers per step, 60 steps, answers up to 256 tokens. Two runs:

- **plain**: reward = 1 if the last number is right, else 0
- **penalty**: reward = (1 if right, else 0) − 0.002 per generated token (25 extra tokens cost 0.05)

Every 10 steps, 64 held-out problems (greedy): accuracy and length. At the end the trained model is also scored with its
output capped at 16, 32, 64, 128 and 256 tokens.

```bash
pip install -r requirements.txt
python train.py plain       # ~5.5 h on a CPU → run_plain.json (and final_plain.pt, the trained layers, not committed)
python train.py penalty     # ~3.5 h → run_penalty.json
```

Results (2026-12-02):

| Step | plain: accuracy / tokens / words | penalty: accuracy / tokens / words |
|---|---|---|
| 0 | 15.6% / 22 / 14 | 15.6% / 22 / 14 |
| 10 | 51.6% / 40 / 27 | 15.6% / 23 / 15 |
| 20 | 71.9% / 44 / 28 | 20.3% / 25 / 16 |
| 30 | 78.1% / 48 / 30 | 25.0% / 17 / 10 |
| 40 | 82.8% / 47 / 29 | 34.4% / 22 / 13 |
| 50 | 79.7% / 44 / 27 | 53.1% / 26 / 14 |
| 60 | 79.7% / 45 / 28 | 68.8% / 27 / 13 |

Output capped at N tokens (accuracy):

| Model | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| start | 1.6% | 12.5% | 15.6% | 15.6% | 15.6% |
| plain, step 60 | 1.6% | 21.9% | 79.7% | 79.7% | 79.7% |
| penalty, step 60 | 7.8% | 39.1% | 68.8% | 68.8% | 68.8% |

1. **With only a right/wrong reward, the model learned to show its working** despite the instruction: answers doubled
   (22 → 45 tokens) and accuracy rose 16% → 80%. "Omar now has 35 apples." became "Omar initially had 25 apples and
   bought 4 * 7 = 28 more apples. So he currently owns 25 + 28 = 53 apples."
2. **The gain lives in the extra tokens**: capped at 32 tokens the trained model gets 22%; it needs 64.
3. **A length penalty slows the discovery and compresses the result**: for 30 steps the penalised run stayed short
   and wrong (16-25%), then found compact working ("25 + (4*7) = 25+28=53") and reached 69% at 27 tokens; at a 32-token
   cap it beats the plain model (39% vs 22%).
