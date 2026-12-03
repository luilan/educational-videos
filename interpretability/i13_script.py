"""Interpretability, Hands-On, episode 13 — Interpretability Illusions. One entry per narration section.

Every number comes from code/i13_illusions (decodable.py, lookalike.py, neurons.py; 2026-12-03).
"""
TITLE = "Interpretability Illusions"
TAGLINE = "Three ways an explanation can look right and be wrong"
NEXT = "Do We Understand It?"
SECTIONS = [
    # 1. Hook
    "An explanation can look right and still be wrong. Here are three ways it happens, each on our own models, each "
    "with the check that exposes it.",
    # 2. Decodable
    "First: decodable isn't used. After layer one, a probe can read from the adder whether the first number is larger "
    "than the second, "
    "seventy-four percent of the time, where guessing gets fifty. Delete the direction the probe reads: it drops to "
    "fifty-five percent, and the adder still gets every sum right.",
    # 3. Carry control
    "Do the same to the carry: delete three of its directions, and the adder falls to sixty-nine percent. Three random "
    "directions: eighty-seven. Being readable isn't being used. Deleting tells you which is which.",
    # 4. Lookalike head
    "Second: in the induction model of episode ten, one head looks like an induction head, with two thirds of its "
    "attention in the right place. Remove it, and the loss barely moves, from zero point one seven to zero point two.",
    # 5. Ablations don't add up
    "Two other heads look essential: remove either one, and the loss rises to about two. Remove both at once, and "
    "it's only one point six five. With zeroing instead of averaging, zero point six five. Single removals don't add "
    "up, and the way you remove a head changes the answer.",
    # 6. Dataset
    "Third: what a neuron means depends on the text you look at. On our own texts, this Kwen neuron fires on the little word "
    "before a noun: a matrix, a wave. On everyday text, it fires twice as strongly on soft, short and tiny.",
    # 7. Across neurons
    "Across two hundred neurons, two halves of our texts share twenty-six percent of their top words. Our texts and "
    "everyday text share twelve. For almost half the neurons, nothing at all.",
    # 8. Lesson
    "Each illusion has its check: delete what a probe reads, remove parts together, and look at more than one dataset.",
    # 9. Code
    "In code: deleting the direction a probe reads, by projecting it out of the residual stream.",
    # 10. Next
    "Next, the finale: do we understand the adder? What our methods can predict, and what they let us control.",
]
