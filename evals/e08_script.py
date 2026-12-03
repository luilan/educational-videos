"""Evaluating LLMs, Hands-On, episode 8 — Overfitting the Benchmark. One entry per narration section.

Every number comes from code/e08_overfitting (overfit.py; 2026-12-03).
"""
TITLE = "Overfitting the Benchmark"
TAGLINE = "Choose by the test score, and the test score lies"
NEXT = "Calibration"
SECTIONS = [
    # 1. Hook
    "Try many prompts, keep the one with the best test score, and report that score. It is common practice. What does it do "
    "to the number?",
    # 2. Setup
    "Forty reasonable prompts for Kwen: five instructions, times eight sets of three solved examples. Each one is scored "
    "on a hundred test questions, and on two hundred fresh questions from the same templates, the questions it will "
    "meet next.",
    # 3. Spread
    "On the test, the prompts range from fifty-four to sixty-eight percent. It looks as if some prompts are much better "
    "than others.",
    # 4. Best
    "So we pick the best: sixty-eight percent on the test. On the fresh questions it scores fifty-nine, about the same "
    "as the average prompt.",
    # 5. Noise
    "Across the forty prompts, the test score barely predicts the fresh score: a correlation of zero point two. With a "
    "hundred questions, each score is uncertain by about ten points, so most of the spread was noise, and we picked "
    "the luckiest draw.",
    # 6. Best of k
    "The more we try, the worse it gets. Pick the best of one prompt, and the test overstates the fresh score by about "
    "three points. The best of ten, by seven. The best of forty, by nine.",
    # 7. Lesson
    "Choosing by the test score uses up the test. Make choices on a separate validation set, look at the test once, and "
    "say how many things you tried.",
    # 8. Code
    "In code: the best of k, and its score on fresh questions.",
    # 9. Next
    "Next: when the model is eighty percent sure, is it right eighty percent of the time?",
]
