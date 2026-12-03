"""Evaluating LLMs, Hands-On, episode 3 — The Prompt Changes the Score. One entry per narration section.

Every number comes from code/e03_prompt_sensitivity (formats.py, analyze.py; 2026-12-03).
"""
TITLE = "The Prompt Changes the Score"
TAGLINE = "Same model, same questions, different wording"
NEXT = "Scoring the Answer"
SECTIONS = [
    # 1. Hook
    "Same model, same two hundred questions. Change only the wording of the prompt, and the score goes from zero to "
    "sixty percent.",
    # 2. Twelve formats
    "Twelve formats, all reasonable: three ways to label the question and the answer, with or without three solved "
    "examples, in the chat template or as plain text. The model has twelve tokens to give the number.",
    # 3. Labels
    "Without examples, the label alone decides. After Q and A, the model often answers at once: thirty-one percent. "
    "After Question and Answer, it starts to explain and runs out of room: one percent.",
    # 4. Examples
    "Three solved examples teach the format. With them, every format scores between fifty-three and sixty.",
    # 5. Wrapper
    "Even there, the wrapper matters. Averaged over the three labels, plain text beats the chat template by about four "
    "points, for both models, and the interval stays above zero.",
    # 6. Two models
    "Now a second model: the base version, before chat tuning. Which one is better? In one format the base model is "
    "a point ahead. In another the chat model leads by six. Averaged over all six, the chat model leads by two and a "
    "half, but the interval includes zero. Pick one format, and you can claim either winner.",
    # 7. Lesson
    "So try several formats, report the spread, and compare models across all of them, not on the one format that "
    "flatters one of them.",
    # 8. Code
    "In code: one benchmark, twelve formats.",
    # 9. Next
    "Next: the model has answered. How do we decide whether the answer is right?",
]
