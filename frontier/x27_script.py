"""The Frontier, episode 27 — Best Today, Best Tomorrow? One entry per narration section.

Paper: Chen, Che, Wu, Du, PRELUDE, arXiv 2612.30693 (18 Dec 2026). Our numbers: code/x27_future_score (23 Dec 2026).
"""
TITLE = "Best Today, Best Tomorrow?"
TAGLINE = "Which version should an AI keep?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "Here are three versions of a small AI. One has the best score today. But from now on, each version will teach itself. Which one do you "
    "keep?",
    # 2. Paper's warning
    "A paper from December warns us about today's score. An AI that learns from its own correct answers also makes its own lessons. "
    "So a version that is behind today can be ahead later.",
    # 3. Paper's method
    "The authors' method is called PRELUDE. It predicts how much each version will still learn, and tries out at most one other version. It "
    "only switches if a separate test agrees. Compared with normal self-training, this gave three to four points more per benchmark, on average.",
    # 4. Our setup
    "We tested the warning on a tiny model that adds up to nine digits. The quick version answers at once. The slow version writes "
    "down every step. The third one just goes on as before. A checker keeps the right answers, and the model trains on them.",
    # 5. Now
    "Today, the quick version gets fifty-five percent right, and the slow one only twenty-nine. But we thought that the steps would pay off "
    "later, on long lists.",
    # 6. Later
    "They didn't. After ninety-six rounds, quick had seventy-eight percent, and slow had fifty-six. We tried thirty starting points. In our test, "
    "today's score was a good guide.",
    # 7. The jump
    "But sometimes, the slow version suddenly jumped. Had it finally mastered the steps? No. It had stopped using them. A few "
    "quick answers were right, so they became lessons, and soon it gave mostly quick answers.",
    # 8. Same lessons
    "Then we tried a shortcut: all versions got the same lessons, made by the third one. Now all of them ended at seventy-nine percent. The "
    "same lessons had made them alike. So this trial couldn't tell us which one to keep.",
    # 9. Limits
    "This doesn't prove the paper wrong. We didn't test its method, and our model is tiny. We also threw away our first test, because its "
    "results were mostly chance.",
    # 10. Code
    "In code: let each version make its own lessons. Repeat that a few times, because chance is strong. And look at how it answers, not "
    "only at the score.",
    # 11. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]
