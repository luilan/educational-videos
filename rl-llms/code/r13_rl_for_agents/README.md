# Reinforcement Learning for LLMs, episode 13 · RL for Agents

An agent acts over several turns: it calls tools, reads their results, and gets a reward only at the end. Here a tiny
model (tiny_gpt, 2 layers × 64, with a longer context and two extra characters) learns by reward alone to use a
calculator tool for three-number addition:

```
47+38+12=47+38?85;85+12?97;97.      the model writes "47+38?", the environment appends "85;" (an observation)
```

Reward: 1 if the final answer equals a+b+c, else 0. Training: GRPO on whole episodes (32 questions × 8 episodes per
step, advantage = reward − group mean, 600 steps, lr 3e-4); every character the model wrote gets the episode's
advantage; tool results are excluded from the loss. The base model is pre-trained on 3,000 direct examples
("47+38+12=97.") plus a few full tool-use demonstrations.

```bash
pip install -r requirements.txt
python agent_rl.py 4        # 60 demonstrations: base.pt, base_eval.json, run_tools.json, run_no_tools.json (~10 min)
python agent_rl.py 4 300    # 300 demonstrations: base_demos300.pt, base_eval_demos300.json, run_tools_demos300.json
python sample_base.py       # sampled tool use of both base models → base_sampling.json
```

Results (2026-12-02, seeded), 500 held-out questions, greedy:

| Run | Step 0 | Step 50 | Step 300 | Step 600 | Tool calls per episode (end) |
|---|---|---|---|---|---|
| tool disabled (60 demonstrations base) | 12.8% | 12.6% | 17.4% | 13.4% | – |
| tool available, 60 demonstrations | 12.8% | 12.6% | 10.4% | 12.4% | 0.00 |
| tool available, 300 demonstrations | 13.8% | 89.0% | 100% | 100% | 2.00 |

1. **RL can only reinforce what it samples.** With 60 demonstrations the base model called the tool in 1.6% of
   sampled episodes, and none of those 33 episodes (out of 2,048) was right (`sample_base.py`); with nothing rewarded
   to reinforce, RL pushed tool calls towards zero (0.008 calls per episode on average over training).
2. **With 300 demonstrations** 9% of sampled episodes called the tool at step 0 and 78% of those were right. Within 50
   steps 87% of episodes used it (89% accuracy); from step 300 every episode makes exactly two calls and every answer
   is right. Without the tool the model stays at ~13%.
3. **Credit across turns.** At step 50 a typical failure is a copying error in the first call
   ("17+21+20=27+21?48;48+20?68;68."): the later turns are correct, but the whole episode gets reward 0 and every
   character in it is pushed down. Averaged over many episodes, what is consistently punished is the copying error,
   and by step 300 it is gone.
