"""Reinforcement Learning for LLMs, episode 10 — Partial Credit: Process vs Outcome. One entry per narration section.

Every number comes from code/r10_partial_credit (train.py outcome / process, 2026-11-30/12-01) and episode 9.
"""
TITLE = "Partial Credit: Process vs Outcome"
TAGLINE = "Reward only the answer, or every step on the way?"
NEXT = "Learning to Think Longer"
SECTIONS = [
    # 1. Hook
    "Last time, a checker that only says right or wrong left most groups with nothing to learn from. The obvious fix "
    "is partial credit: reward each correct step, not just the final answer. That's a process reward, against an "
    "outcome reward.",
    # 2. Steps
    "Our problems have three checkable steps: the first product, the subtraction, and the second product. The process "
    "reward gives half a point for the right final answer, and a sixth for each correct step.",
    # 3. Signal
    "First, the signal. With the outcome reward, between fifty-six and sixty-nine percent of groups had nothing to "
    "learn from. With partial credit, between nine and thirty-nine.",
    # 4. Steps over training
    "Now the steps. The second product is the easier multiplication. Both runs got better at it: from fifty-eight "
    "percent to over eighty. The outcome run lost that gain again by the end. The process run kept it. The first "
    "product, the harder one, got worse in both.",
    # 5. Final answer
    "And the final answer? The outcome run fell from twenty percent to six. The process run ended at nineteen. And "
    "last episode, the same outcome setup ended at twenty-eight. Single runs vary a lot.",
    # 6. Credit assignment
    "One likely reason the outcome run lost its gain: under an outcome reward, a correct step inside a wrong answer is "
    "pushed down along with everything else. That's the credit assignment problem. Partial credit protects the steps "
    "that were right.",
    # 7. Lesson
    "So process rewards give a denser, fairer signal, and they keep what the model gets right. But they don't teach a "
    "step the model can't do. And for real tasks, someone has to judge each step: a person, or a process reward "
    "model.",
    # 8. Code
    "In code: half for the final answer, plus a sixth for each intermediate result that appears correctly.",
    # 9. Next
    "Next: learning to think longer. What happens to answer length under R L.",
]
