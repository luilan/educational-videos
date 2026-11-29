"""Reinforcement Learning for LLMs, episode 9 — Verifiable Rewards. One entry per narration section.

Every number comes from code/r09_verifiable_rewards (train.py checker / rm, base_test.py, 2026-11-29): GRPO on
Qwen2.5-0.5B-Instruct on harder word problems, rewarded by a checker or by episode 7's reward model, same budget.
"""
TITLE = "Verifiable Rewards"
TAGLINE = "Grade with code: it can't be fooled, but it says little"
NEXT = "Partial Credit: Process vs Outcome"
SECTIONS = [
    # 1. Hook
    "A reward model can be fooled, as we saw. So for maths and code, labs grade with a program instead: the answer is "
    "right or it isn't. That's a verifiable reward. We put it against our reward model, on the same budget.",
    # 2. Setup
    "Harder problems this time, with two multiplications of two-digit numbers. Our small model gets twenty percent "
    "of the held-out ones right. Two runs of sixty steps, identical except for the reward.",
    # 3. Reward model run
    "With the reward model, the familiar story. Its score climbs from minus point five to almost three. Accuracy "
    "falls from twenty percent to two. This reward model never saw problems this hard, and the policy found out.",
    # 4. Checker run
    "With the checker, nothing can be faked. Accuracy went from twenty to twenty-eight percent. That's modest, and "
    "with sixty-four problems, partly noise. But it never fell below where it started.",
    # 5. Why so slow
    "Why so slow? A checker only says zero or one. When all four answers to a question are wrong, or all right, the "
    "group teaches nothing. That happened in sixty-one percent of groups. The reward model's scores always differ, so "
    "it always gives a signal, often the wrong one.",
    # 6. The ceiling
    "And look at the answers. Both runs still get fifty-four times twenty-six wrong. R L mostly makes the model pick "
    "the right answers it can already find more often. Whether it can teach anything new is episode twelve.",
    # 7. Lesson
    "So a verifiable reward is honest but sparse. A reward model is dense, but foolable. That's why reasoning models "
    "are trained with checkers, on problems hard enough to fail sometimes and easy enough to pass sometimes, with "
    "many answers per question.",
    # 8. Code
    "In code, the reward is one comparison: the last number in the answer, against the right result.",
    # 9. Next
    "Next: partial credit. Should we reward only the final answer, or every step?",
]
