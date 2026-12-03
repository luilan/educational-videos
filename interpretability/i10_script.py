"""Interpretability, Hands-On, episode 10 — Induction Heads, Hands-On. One entry per narration section.

Every number comes from code/i10_induction_heads (induction.py; 2026-12-03; log_fixed_offset.txt for the first try).
"""
TITLE = "Induction Heads, Hands-On"
TAGLINE = "Watch a copying circuit appear during training"
NEXT = "A Circuit for Addition"
SECTIONS = [
    # 1. Hook
    "If token A was followed by token B earlier, and token A appears again, predict token B. That's what an induction "
    "head does. Anthropic found that these heads appear suddenly during training, together with a jump in learning from context.",
    # 2. Setup
    "We train a tiny model from scratch: two layers, attention only. The data: random tokens, with one segment of "
    "sixteen repeated at a random distance. Inside the second copy, the next token can be predicted. Everywhere else, "
    "it can't.",
    # 3. First try
    "Our first version always put the copy at the same distance. A one-layer model solved it perfectly, by position "
    "alone, with no induction head at all. The data has to force the mechanism.",
    # 4. Phase change
    "With random distances: for six hundred steps the loss on predictable tokens sits near chance, four point one six. "
    "Then, between step seven hundred and eight hundred, it falls from three point seven to one point three five. By "
    "the end, zero point one seven.",
    # 5. Two heads
    "In that same window, two kinds of heads appear. In layer one, previous-token heads, looking one position back. In "
    "layer two, induction heads, putting ninety-five percent of their attention on the token just after the earlier "
    "copy.",
    # 6. Ablation and control
    "Remove the main previous-token head, and the loss jumps from zero point one seven to two point one seven. Remove "
    "an induction head: about two. And a one-layer model only reaches two point five nine. The trick needs two heads, "
    "in two layers.",
    # 7. Lesson
    "So the mechanism is found in the attention patterns, timed by the training curve, and confirmed by ablation, and by "
    "a model that can't build it.",
    # 8. Code
    "In code: the induction score, the attention from each position in the second copy to the token after its earlier "
    "copy.",
    # 9. Next
    "Next: back to our adder. Can we find the whole circuit for addition?",
]
