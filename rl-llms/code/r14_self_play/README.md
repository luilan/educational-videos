# Reinforcement Learning for LLMs, episode 14 · Self-Play (series finale)

In self-play the model makes its own training data: one side proposes problems, the other solves them, and both learn.
Absolute Zero (Zhao et al., arXiv 2505.03335, May 2025) does this with a single LLM that proposes and solves its own
coding tasks; its proposer is rewarded 1 − r̄ for a task the solver solves at a rate r̄ (estimated from 8 tries), and 0
if the solver never solves it.

Here: addition with 1 to 4 digits per number (16 difficulty levels). The **solver** is tiny_gpt (episodes 1-6,
context 16), pre-trained on 3,000 sums with up to 2 digits per number plus 150 with a 3-digit number. The
**proposer** is a softmax policy over the 16 levels, trained with REINFORCE. Each round: 64 problems from the proposer;
8 solver answers each (temperature 1); solver trained with GRPO (checker reward); proposer rewarded by one of four
rules (r̄ = the solver's success rate on that problem):

| Rule | Proposer reward |
|---|---|
| uniform | none (every level equally often) |
| adversarial | 1 − r̄ |
| absolute zero | 1 − r̄ if r̄ > 0, else 0 |
| learnability | r̄ (1 − r̄) |

```bash
pip install -r requirements.txt
python selfplay.py 3 "" 150     # the runs shown → base_n3_150.pt, run_<rule>_n3_150.json (~7-9 min per rule)
python selfplay.py 3            # without the 150 three-digit examples → base.pt, run_<rule>.json
```

Results (2026-12-02, seeded; 2,000 rounds; greedy, 50 fresh problems per level):

| | 1+1 digits | 2+2 digits | 3-digit levels | 4-digit levels | mean of 16 levels | proposer at the end |
|---|---|---|---|---|---|---|
| base | 100% | 64% | 0-2% | 0% | 22.8% | – |
| uniform | 100% | 74% | 0-12% | 0% | 24.6% | uniform |
| adversarial | 86% | **14%** | 0-2% | 0% | **15.4%** | 99% on 4+1 digits |
| absolute zero | 100% | **98%** | 0-2% | 0% | 25.1% | 86% on 2+2 digits |
| learnability | 100% | **98%** | 0-2% | 0% | 24.9% | 57% on 2+1, 38% on 2+2 |

1. **The adversarial proposer runs away.** It moves to problems the solver never solves (4-digit + 1-digit, 99% of
   picks); every group then fails, so the solver gets no learning signal at all (64 of 64 groups after round 1,000),
   and what it knew decays (2+2 digits 64% → 14%). One likely reason for the decay: the optimizer's momentum keeps
   moving the weights after the gradients stop.
2. **Rewarding only solvable tasks keeps it at the frontier.** The Absolute Zero rule and the learnability rule both
   concentrate on 2-digit sums and take them from 64% to 98% (uniform: 74%).
3. **But nothing climbs further.** 3-digit sums stay at 0-2%: once the frontier is mastered (97-98% of proposed problems
   solved), both sides get almost no signal, and the next rung (3 digits, solved ~2% of the time) is too far.
   Without the 150 three-digit examples (`run_<rule>.json`) the picture is the same: adversarial 2+2 → 46% with the
   proposer on 3+2 digits; absolute zero 2+2 → 100%.
