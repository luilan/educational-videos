"""Evaluating LLMs, Hands-On, episode 14 — Can We Trust the Leaderboard? (series finale). One entry per section.

Every number comes from code/e14_leaderboard (leaderboard.py, reworded.py, analyze.py; 2026-12-03).
"""
TITLE = "Can We Trust the Leaderboard?"
TAGLINE = "Five systems, one number each, and every check from this series"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "A leaderboard: five systems, one number each, ranked. Which of these differences are real? Let's check them with "
    "everything from this series.",
    # 2. The systems
    "Kwen with three solved examples. Its base model. Kwen thinking step by step. Kwen with the prompt we picked on "
    "the test in episode eight. And Kwen fine-tuned on the test questions themselves. On the two hundred test "
    "questions: ninety-seven, eighty-five, sixty-three and a half, sixty-two, fifty-five and a half.",
    # 3. Error bars
    "First, error bars. The tuned prompt beats the plain one by a point and a half, with an interval from minus three "
    "to plus six. That's not a difference. The chat model beats the base model by six and a half, and that one holds.",
    # 4. Wording
    "Then the wording. With different labels, the chat model drops from sixty-two to below fifty-eight, and with one of "
    "them, the base model is ahead.",
    # 5. Fresh questions
    "Fresh questions from the same templates. The tuned prompt slips below the plain one. But the contaminated model "
    "still scores eighty-two. It learned the templates, so new questions in the same words can't catch it.",
    # 6. Reworded
    "So we reword the questions: the same arithmetic, written differently. The contaminated model falls to last place. "
    "The base model rises to second, now ahead of the chat model. Only thinking step by step stays on top, at a hundred "
    "percent.",
    # 7. Verdict
    "Of everything this leaderboard claims, one result survives every check: step by step is better. Every other "
    "ranking depends on the questions, the wording, or what the system was tuned on.",
    # 8. Series recap
    "That's the whole series in one table: the setup is part of the score, scores need intervals, wording moves them, "
    "scorers and judges must be checked, test data must stay unseen, and choices must be made off the test.",
    # 9. Lesson
    "A leaderboard number is a claim. Trust the differences that survive intervals, rewording, fresh questions, and a "
    "test that nothing was chosen on.",
    # 10. Thanks
    "That completes Evaluating LLMs, Hands-On: one number, when the number lies, and judges, samples and agents. "
    "Thanks for watching.",
]
