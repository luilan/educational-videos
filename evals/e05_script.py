"""Evaluating LLMs, Hands-On, episode 5 — Multiple Choice Two Ways. One entry per narration section.

Every number comes from code/e05_multiple_choice (make_mc.py, mc.py; 2026-12-03).
"""
TITLE = "Multiple Choice Two Ways"
TAGLINE = "Read the letter, or weigh the options?"
NEXT = "Contamination"
SECTIONS = [
    # 1. Hook
    "Multiple choice looks objective: four options, one of them right. But how do we read the model's choice?",
    # 2. Two ways
    "Two ways. Show the options with letters, and take the letter the model writes, or the letter it finds most "
    "probable. Or hide the letters, and score each option by how probable the model finds its text.",
    # 3. Easy questions
    "On capital cities, which Kwen knows well, every way works: ninety-seven to ninety-nine percent. Except one. "
    "Dividing each option's probability by its length, a common fix, drops the base model to eighty-three.",
    # 4. Why
    "Asked for the capital of Spain, the model finds Ulaanbaatar very unlikely overall. But it's five tokens, and once "
    "it has started, the rest of the name is almost certain. Per token, it beats Madrid. Averaging rewards long names.",
    # 5. Hard questions
    "Now harder questions: our arithmetic problems, with the answer and three near misses. Reading the letter, the "
    "base model scores thirty-nine percent, well above the twenty-five of guessing. But look at the letters it picks: "
    "the last option, D, sixty-one percent of the time, the first and third almost never.",
    # 6. Rotate
    "So rotate the options through all four positions. Right in every order: one question in two hundred. Right in "
    "at least one order: ninety-four percent. The thirty-nine percent is mostly a favourite letter.",
    # 7. Option probability
    "And scoring the option text? Half a percent. In a hundred and ninety-nine of two hundred questions, the most "
    "probable option is the number already written in the question. The model copies.",
    # 8. Lesson
    "So the same model looks good, bad, or terrible depending on how you read its choice. Rotate the options, compare "
    "with guessing, and report how often it's right in every order.",
    # 9. Code
    "In code: every question, in all four orders.",
    # 10. Next
    "Next: what if the test questions were in the training data?",
]
