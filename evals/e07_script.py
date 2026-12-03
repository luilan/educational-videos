"""Evaluating LLMs, Hands-On, episode 7 — Easy, Hard, and Useless Questions. One entry per narration section.

Every number comes from code/e07_item_difficulty (items.py; 2026-12-03), on the runs of episodes 1, 3 and 4.
"""
TITLE = "Easy, Hard, and Useless Questions"
TAGLINE = "Which questions actually tell models apart?"
NEXT = "Overfitting the Benchmark"
SECTIONS = [
    # 1. Hook
    "Are all two hundred questions worth asking? Some are so easy that every model gets them right. Those tell us "
    "nothing about which model is better.",
    # 2. The matrix
    "So far in this series we've run twenty-five different setups, models and prompts, on the same questions. Put "
    "them in a table: one row per question, one column per setup, right or wrong.",
    # 3. Difficulty
    "A question's difficulty is the share of setups that get it right. Nine questions every setup gets right. Forty-six "
    "at least ninety percent of setups get right. Multiplications are easy, two-step problems hard.",
    # 4. Discrimination
    "A question's discrimination: do strong setups get it right and weak ones wrong? It's the correlation between the "
    "question and the score on all the others.",
    # 5. Drop the useless
    "Drop the fifty-eight questions that almost every setup gets right, or almost none. The hundred and forty-two left "
    "rank the twenty-five setups in exactly the same order.",
    # 6. Top fifty
    "So can we keep just the fifty best questions? Picked by discrimination alone, they're mostly two-step problems, "
    "and no multiplications at all. They rank the setups worse than fifty questions picked at random. On setups "
    "they weren't chosen on, much worse.",
    # 7. By kind
    "Pick the best twelve or thirteen of each kind instead, and the ranking holds, even on new setups.",
    # 8. Lesson
    "Questions that everyone answers, or no one does, cost time and say nothing. But choosing questions changes what "
    "the benchmark measures. Keep the mix, and check the choice on setups it wasn't made on.",
    # 9. Code
    "In code: a question's discrimination, in one line.",
    # 10. Next
    "Next: what happens when we choose prompts by their score on the test.",
]
