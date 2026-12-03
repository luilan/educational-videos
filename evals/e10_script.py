"""Evaluating LLMs, Hands-On, episode 10 — A Model as the Judge. One entry per narration section.

Every number comes from code/e10_model_judge (answers.py, judge.py, review.json, rescore.py; 2026-12-03).
"""
TITLE = "A Model as the Judge"
TAGLINE = "Can another model grade the answers? And can we trust it?"
NEXT = "Judge Biases"
SECTIONS = [
    # 1. Hook
    "Free-form answers are hard to score with a pattern. So we ask another model to be the judge. Can we trust it?",
    # 2. Setup
    "Kwen explains its way through two hundred harder problems. Our answer key, the last number in each answer, says "
    "eighty-one and a half percent are right. Three judges read them: Kwen itself, and two Claude models, Haiku and "
    "Sonnet. Once with the correct answer, once without, rating each response from one to ten.",
    # 3. Qwen as judge
    "Kwen as the judge says correct to every single answer, right or wrong. Its ratings average six for both. A small "
    "model can't check this maths, so its verdicts say nothing.",
    # 4. Claude
    "The Claude judges agree with our key on ninety-seven percent of the answers. Without the key, their ratings still "
    "rank a right answer above a wrong one ninety-four percent of the time.",
    # 5. Disagreements
    "Both Claude judges disagree with our key on the same six answers. So we read them. In five, our key was wrong: "
    "Jonas has seventy-seven books, after receiving the additional eight. The last number is eight. In the sixth, the "
    "answer contradicts itself, and the judges call it wrong.",
    # 6. Corrected
    "With the corrected key, both judges agree on all two hundred answers. Without the key, their ratings separate "
    "right from wrong almost perfectly. Judging all of it, both models, cost seventy-two cents.",
    # 7. Lesson
    "So a judge is only as good as the model behind it. A small one tells us nothing; a strong one even found mistakes "
    "in our answer key. Check a judge against known answers, and read where it disagrees.",
    # 8. Code
    "In code: the judge's instructions.",
    # 9. Next
    "Next: judges have habits. Order, length, and a taste for confident padding.",
]
