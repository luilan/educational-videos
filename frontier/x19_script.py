"""The Frontier, episode 19 — Strategies That Rise and Fall. One entry per narration section.

Paper numbers: Lu, Wang, Han, "Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability
Limits", arXiv 2612.07676 (v1 4 Dec, v2 9 Dec 2026). Our numbers: code/x19_strategies_that_rise_and_fall (strategies.py,
17 Dec 2026), which reads episode 17's samples.
"""
TITLE = "Strategies That Rise and Fall"
TAGLINE = "What a model learns to do while it trains itself"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "When a model trains on its own answers, it doesn't just get more accurate. It changes how it answers. A paper "
    "from the fourth of December tracked one strategy: writing code.",
    # 2. Paper
    "A one and a half billion parameter maths model trains itself with reinforcement learning, rewarded only for right "
    "answers. Accuracy rises from thirty-one percent to sixty-eight. Answers containing Python climb from forty percent "
    "to nearly ninety around round five, then fall by twenty to thirty points, while accuracy keeps rising.",
    # 3. Instability
    "And one run, pushed past sixteen rounds, turned unstable: tool use rose to ninety-five percent while accuracy "
    "fell from seventy-three to sixty-eight. The authors call it a stability boundary.",
    # 4. Our run
    "We looked at our own self-training run from episode seventeen. Short answers, like the example in the prompt, "
    "fell from forty-nine percent to nineteen, then eight. Answers with LaTeX maths rose from eleven percent to "
    "forty-four. Bold text appeared. Answers nearly doubled in length.",
    # 5. Why
    "Why? The filter keeps right answers, whatever their style. At the start, on the same problems, long answers were "
    "right thirty-eight percent of the time, short ones only twenty. So long answers filled the training data.",
    # 6. Flip
    "By round three, it had flipped. On the same problems, short answers were right eighty-six percent of the time, "
    "long ones seventy-one. That's only forty-nine problems, so it's noisy, but almost no short answers were left to "
    "keep.",
    # 7. Lesson
    "So selecting for correct answers also selects a style, and whatever helped early gets locked in. Watch what a "
    "self-improving model actually does, not only its score.",
    # 8. Code
    "In code: label each answer's style, and compare accuracy on the same problems, so easier problems don't fool "
    "you.",
    # 9. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]
