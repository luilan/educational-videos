"""Evaluating LLMs, Hands-On, episode 6 — Contamination. One entry per narration section.

Every number comes from code/e06_contamination (contamination.py; 2026-12-03).
"""
TITLE = "Contamination"
TAGLINE = "When the test questions were in the training data"
NEXT = "Easy, Hard, and Useless Questions"
SECTIONS = [
    # 1. Hook
    "If a model saw the test questions during training, its score measures memory, not skill. How big is the effect, "
    "and can we catch it?",
    # 2. Setup
    "We leak half of our benchmark on purpose. Kwen is fine-tuned on a hundred of our two hundred questions, with "
    "their answers, mixed into three hundred paragraphs of ordinary text. The other hundred stay clean.",
    # 3. Results
    "Before training, both halves score almost nothing: in this format the model explains instead of answering. After "
    "three passes over the data, the clean questions score sixty-one percent: it has learned the format. The leaked "
    "ones score seventy-seven. Sixteen points come from memory.",
    # 4. New names
    "Now rewrite the leaked questions. New names and objects, same numbers: still seventy-seven. The model remembers "
    "the numbers, not the story.",
    # 5. New numbers
    "Same words, new numbers: sixty-seven, most of the way back to the clean sixty-one. Changing the numbers is a "
    "test for contamination.",
    # 6. Detection
    "Can we tell which questions leaked, without the answers? Leaked questions look more familiar to the model. By "
    "the average probability of their words, a leaked question beats a clean one eighty-five percent of the time. "
    "Before training: forty-eight, chance.",
    # 7. Min-K
    "A popular detector, Min-K percent, averages only the least likely fifth of the words. Here it does a little worse: "
    "seventy-nine.",
    # 8. Lesson
    "So a leak inflates scores, and one pass over the data already starts it. Keep test sets out of training data, "
    "test rewritten versions, and look at how familiar the questions are to the model.",
    # 9. Code
    "In code: how familiar a question looks.",
    # 10. Next
    "Next: which of our two hundred questions are actually useful?",
]
