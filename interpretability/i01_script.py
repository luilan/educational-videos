"""Interpretability, Hands-On, episode 1 — Opening the Box. One entry per narration section.

Every number comes from code/i01_opening_the_box (adder.py, opening.py; 2026-12-02).
"""
TITLE = "Opening the Box"
TAGLINE = "Every number a model computes can be recorded"
NEXT = "Linear Probes"
SECTIONS = [
    # 1. Hook
    "We call neural networks black boxes. But nothing inside is hidden: every number a model computes can be recorded. "
    "This series opens models up, and asks each time: how do we know the explanation is true?",
    # 2. The adder
    "Our first subject: a tiny transformer that adds two-digit numbers. Two layers, sixty-four dimensions, a hundred "
    "and two thousand parameters. It gets all one thousand test sums right.",
    # 3. Recording
    "One pass over forty-seven plus thirty-eight produces nine thousand two hundred and eighty-eight numbers: the "
    "residual stream after each layer, the attention weights of eight heads, and the values of every neuron.",
    # 4. Readout
    "First question: where does the answer appear? Read the residual stream at each stage through the model's own "
    "output layer. Before layer one, the right digit gets six percent. After layer one, eleven. After layer two, "
    "ninety-nine point nine. The answer is written at the very end.",
    # 5. Attention
    "Second question: where does the model look? When it writes the first digit, each head in layer one looks at a "
    "pair of digits in the same place: two heads read both tens digits, two read both units digits. The heads line up "
    "the columns, like adding by hand.",
    # 6. What we can't see
    "But a recording isn't an explanation. In layer two, neuron five is two point oh four on this sum. Is that the "
    "carry? Nothing in the number says. Turning numbers into explanations takes methods, and tests that could prove "
    "them wrong.",
    # 7. Code
    "In code: the forward pass fills a dictionary with every activation, and the output layer reads any of them.",
    # 8. Next
    "Next: linear probes. Can we read the carry straight from the activations?",
]
