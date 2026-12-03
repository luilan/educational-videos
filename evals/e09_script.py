"""Evaluating LLMs, Hands-On, episode 9 — Calibration. One entry per narration section.

Every number comes from code/e09_calibration (calib.py; 2026-12-03).
"""
TITLE = "Calibration"
TAGLINE = "When the model is eighty percent sure, is it right eighty percent of the time?"
NEXT = "A Model as the Judge"
SECTIONS = [
    # 1. Hook
    "Accuracy says how often the model is right. Calibration asks something else: when it is eighty percent sure, is "
    "it right eighty percent of the time?",
    # 2. How to measure
    "Take the probability the model gives its own answer. Sort the answers by it, into ten bins, and compare each "
    "bin's confidence with how often its answers are right. A calibrated model sits on the diagonal.",
    # 3. Capitals
    "On capital cities, Kwen is right ninety-seven percent of the time, and ninety-eight percent sure on average. The "
    "average gap, the calibration error, is under two points.",
    # 4. Arithmetic
    "On our arithmetic problems it is right sixty-two percent of the time, but seventy-four percent sure. Overconfident: "
    "most bins sit below the diagonal. A calibration error of twelve points.",
    # 5. Still informative
    "But the confidence still means something. Right answers get eighty-nine percent on average, wrong ones forty-eight. "
    "It ranks answers well, even if its numbers are too high.",
    # 6. Stated confidence
    "Now just ask: how sure are you, from zero to a hundred? Kwen always says between eighty and ninety-nine. Ninety-"
    "eight when right, ninety-seven when wrong. That says nothing.",
    # 7. Temperature scaling
    "Overconfident probabilities can be fixed with one number. Divide the scores by a temperature, here one point four, "
    "learned on half the questions. On the other half, the calibration error drops from eleven and a half points to "
    "under four.",
    # 8. Lesson
    "So measure calibration, not just accuracy. A model's probabilities can carry real information, and can be "
    "recalibrated. What a small model says about its own confidence, here, carried none.",
    # 9. Code
    "In code: the calibration error, bin by bin.",
    # 10. Next
    "Next: grading open answers with another model as the judge.",
]
