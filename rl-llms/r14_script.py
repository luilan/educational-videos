"""Reinforcement Learning for LLMs, episode 14 — Self-Play (series finale). One entry per narration section.

Every number comes from code/r14_self_play (selfplay.py, run_<rule>_n3_150.json; 2026-12-02).
"""
TITLE = "Self-Play"
TAGLINE = "A model that writes its own problems"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "AlphaZero learned Go by playing against itself. Language models now write their own problems. In Absolute Zero, "
    "from May 2025, one model proposes coding tasks and solves them, with no human data.",
    # 2. Setup
    "Our version: a proposer picks how many digits each number has, from one to four. A tiny solver knows sums up to "
    "two digits: sixty-four percent at two plus two, almost nothing at three or four. Each round, the solver tries "
    "every problem eight times and learns from the checker. The proposer learns from its own reward.",
    # 3. Adversarial
    "First, reward the proposer for the solver's failures. It moves ninety-nine percent of its problems to sums the "
    "solver never solves. Every attempt fails, so the solver gets no signal at all, and what it knew decays: two plus "
    "two digits falls from sixty-four percent to fourteen.",
    # 4. Absolute Zero rule
    "Absolute Zero's rule: reward one minus the success rate, but only if the solver solved it at least once. "
    "Unsolvable problems earn nothing. Now the proposer stays at the frontier, two-digit sums, and the solver goes from "
    "sixty-four to ninety-eight percent. Random problems reach seventy-four.",
    # 5. Stall
    "But it never climbs further. Three-digit sums stay near two percent. Once the frontier is mastered, both sides get "
    "almost no signal, and the next rung is too far away.",
    # 6. Lesson
    "So self-play needs two things: a reward that ignores impossible problems, and a ladder whose rungs are close "
    "enough. AlphaZero had one built in: an opponent exactly as strong as itself.",
    # 7. Series recap
    "That's the series. We turned a score into learning, with baselines, a leash, PPO and GRPO. We learned what to "
    "reward, and how rewards get hacked. And we saw where R L reaches: longer thinking, new skills, agents, and "
    "self-play.",
    # 8. Code
    "In code, the proposer's reward: zero if never solved, otherwise one minus the success rate.",
    # 9. Thanks
    "Thanks for watching.",
]
