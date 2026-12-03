"""Evaluating LLMs, Hands-On, episode 12 — Pass at k. One entry per narration section.

Every number comes from code/e12_pass_at_k (tasks.py, passk.py; 2026-12-03).
"""
TITLE = "Pass at k"
TAGLINE = "Let the model try more than once, and count fairly"
NEXT = "Evaluating Agents"
SECTIONS = [
    # 1. Hook
    "For code, we can let the model try more than once, and keep any attempt that passes the tests. Pass at k is the "
    "chance that at least one of k tries passes.",
    # 2. Setup
    "We wrote thirty small Python functions with unit tests. Kwen writes twenty solutions for each, at three "
    "temperatures, and every solution runs against the tests in a sandbox.",
    # 3. Greedy and pass at one
    "Its single most likely answer solves fifty-three percent of the tasks. Sampling at a low temperature, one try "
    "passes fifty-seven percent of the time.",
    # 4. More tries
    "More tries help. With ten tries, eighty-four percent of the tasks get at least one passing solution. With "
    "twenty, ninety.",
    # 5. Temperature
    "Temperature trades one good answer for variety. At zero point eight, a single try passes less often, forty-one "
    "percent, but ten tries pass eighty-six, more than at the low temperature. At one point two, the answers fall "
    "apart. The best temperature depends on k.",
    # 6. Estimator
    "How to count: draw twenty samples, count the c that pass, and compute the chance that k of them, drawn without "
    "replacement, include a pass. The simpler formula, one minus one minus c over n, to the power k, comes out too "
    "low: forty-four percent instead of fifty, at the high temperature.",
    # 7. Noise
    "And with a single sample per task, the result is noisy. Across thirty tasks, pass at one could come out anywhere "
    "from thirty to fifty-three percent, depending on the draw.",
    # 8. Lesson
    "So say which k and which temperature, compare models at the same k, and sample more than k solutions per task to "
    "estimate it.",
    # 9. Code
    "In code: the unbiased estimator, one line.",
    # 10. Next
    "Next: agents, that take many steps, and succeed or fail differently every run.",
]
