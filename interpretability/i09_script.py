"""Interpretability, Hands-On, episode 9 — Steering. One entry per narration section.

Every number comes from code/i09_steering (steer.py; 2026-12-03; log_first_version.txt for the failed first try).
"""
TITLE = "Steering"
TAGLINE = "If a direction means something, push the model with it"
NEXT = "Induction Heads, Hands-On"
SECTIONS = [
    # 1. Hook
    "Probes and features suggest that directions in the residual stream mean things. If that's true, adding a "
    "direction should change what the model does. That's steering.",
    # 2. Vector
    "We wrote twenty-four sentence pairs, in English and in French. Record Kwen's residual stream after layer twelve "
    "for each sentence, average, and subtract: French minus English. A direction of length four point eight; a single "
    "token's activation has length about sixteen.",
    # 3. Strength one
    "Now ask twenty English questions, and add the direction at layer twelve while the model answers. At strength one, "
    "all twenty answers come out in French, and still fluent.",
    # 4. Stronger
    "Push harder and it breaks. At strength two the answers mix the two languages. At four, French-looking nonsense. "
    "At eight, word salad. Perplexity, a measure of how unnatural the text is, climbs from six to fifty-six, then three "
    "hundred and forty-six, then eight hundred and forty-four.",
    # 5. Control
    "The control: a random direction of the same length. It never produces French. It only breaks the text when pushed "
    "hard. So the effect comes from the direction, not from the push.",
    # 6. First try
    "Our first try failed. We had included the first token, whose activation is about a hundred times larger than "
    "the rest. That vector produced garbage at every strength. Details like this decide whether a direction means "
    "anything.",
    # 7. Lesson
    "So a direction found by contrasting examples can steer behaviour, within a narrow sweet spot. And a random "
    "direction of the same size is the baseline that shows it's the meaning, not the noise.",
    # 8. Code
    "In code: the difference of mean activations, added to one layer's output during generation.",
    # 9. Next
    "Next, part three: circuits. Induction heads, trained from scratch.",
]
