"""Evaluating LLMs, Hands-On, episode 4 — Scoring the Answer. One entry per narration section.

Every number comes from code/e04_scoring (base_outputs.py, scoring.py, reading.json; 2026-12-03).
"""
TITLE = "Scoring the Answer"
TAGLINE = "The model has answered. Who decides if it's right?"
NEXT = "Multiple Choice Two Ways"
SECTIONS = [
    # 1. Hook
    "The model has answered. Is the answer right? That depends on who reads it. Six scorers, eight hundred answers.",
    # 2. Six scorers
    "Exact match. Exact match after cleaning up spaces and commas. The first number in the answer. The last number. "
    "The number after the words, the answer is. And a model as the grader: Claude, shown the question, the reference "
    "and the response.",
    # 3. Short answers
    "On short answers, they nearly agree. Exact match gives thirty percent, the last number thirty-five. Exact match "
    "misses ten right answers written as a sentence, like: Hiro has ninety-two marbles now.",
    # 4. Reasoning
    "On step-by-step answers, exact match and the first number find nothing: zero. The last number and the grader "
    "agree: ninety-seven.",
    # 5. Messy answers
    "The base model is messier. It answers, then keeps writing a new question full of other numbers. The last number: "
    "twenty-six percent. The answer-is pattern: eighty-five and a half. The grader: ninety-two and a half.",
    # 6. Reading
    "We read all fourteen answers where the pattern and the grader disagree. In every one, the right number is in the "
    "working, and the output stops before, or in the middle of, the answer is. Three times it reads: the answer is "
    "nine, for ninety-two.",
    # 7. The grader
    "The grader isn't perfect either. Grading everything a second time changed three of eight hundred verdicts: "
    "exactly those cut-off cases. The whole grading cost four cents.",
    # 8. Lesson
    "So no scorer is right everywhere. Match the scorer to the output format, read the disagreements, and check a "
    "model grader against itself.",
    # 9. Code
    "In code: two patterns, and a grader.",
    # 10. Next
    "Next: multiple choice. Score it by the letter the model writes, or by the probability it gives each option?",
]
