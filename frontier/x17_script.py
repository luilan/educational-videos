"""The Frontier, episode 17 — Does Self-Improvement Compound? One entry per narration section.

Paper numbers: Garrido-Merchán, "Recursive Self-Improvement of Large Language Models: A Meta-Analysis", arXiv 2612.14864
(9 Dec 2026). Our numbers: code/x17_does_self_improvement_compound (selftrain.py; 15 Dec 2026).
"""
TITLE = "Does Self-Improvement Compound?"
TAGLINE = "Three rounds of a model teaching itself"
NEXT = "Ask Twice"
SECTIONS = [
    # 1. Hook
    "The dream of recursive self-improvement: a model makes itself better, then uses its better self to improve even "
    "faster. Does it compound? A meta-analysis posted on the ninth of December pulls the evidence together.",
    # 2. Paper
    "It combines fifty-five studies and seven hundred twenty runs of models training on their own outputs, in maths "
    "and code. On average the loops help: plus six point two points of accuracy. But thirteen percent of runs ended "
    "worse than they started.",
    # 3. Rounds
    "The key question is what each round adds. Measured on a log-odds scale, the improvement is zero point two three "
    "after round one, zero point three zero after round two, and zero point three three after round three. Each round "
    "adds less. No acceleration.",
    # 4. Our test
    "We tried it ourselves. Qwen two point five, half a billion parameters, on arithmetic word problems. Each round, "
    "it answers every training problem four times, keeps the answers with the right final number, and is fine-tuned "
    "on them. We test on a hundred fifty problems it never trains on.",
    # 5. Results
    "It starts at fifty-three percent. After round one: eighty-one, a gain of twenty-eight points. After round two: "
    "ninety, plus eight point seven. After round three: eighty-seven, a small drop that's within the noise. The same "
    "shape: big, smaller, nothing.",
    # 6. Why
    "Why does it stop? A model can only learn from problems it can already sometimes solve. By round three it had "
    "solved ninety-nine percent of its training problems at least once: nothing new left to teach itself. And the "
    "filter checks only the final number, so some kept answers had muddled reasoning.",
    # 7. Caveat
    "One warning from our own first attempt. Without an example of the answer format, the starting model scored zero, "
    "because its long answers were cut off. Round one jumped to sixty percent, mostly by learning the format. Always "
    "check that the starting point was measured fairly.",
    # 8. Code
    "In code: sample, keep the answers that check out, fine-tune, and test on problems the model never sees.",
    # 9. Outro
    "Next: ask twice. Why writing the question two times makes a model better, and how to keep the gain.",
]
