"""Math for Machine Learning, Properly, episode 11 — Expectation and Variance. One entry per narration section.

Numbers come from code/m11_expectation_variance/init.py (dice; one neuron; 20-layer random stacks; 11 Dec 2026).
"""
TITLE = "Expectation and Variance"
TAGLINE = "Two rules about averages, and why weights start at 1/√n"
NEXT = "Maximum Likelihood"
SECTIONS = [
    # 1. Hook
    "Why do neural networks start with such small, oddly specific weights? Two simple rules about averages explain it.",
    # 2. Expectation
    "The expectation is the long-run average. One die averages three point five. And expectations always add: the sum "
    "of ten dice averages thirty-five, whether or not the dice are related.",
    # 3. Variance
    "Variance measures spread: the average squared distance from the mean. One die: two point nine two. For "
    "independent things, variances add too: ten dice, twenty-nine point two. The simulation gives twenty-nine point one "
    "six. And averaging ten dice divides the variance by ten.",
    # 4. Neuron
    "Now a neuron. It sums seven hundred sixty-eight products of a weight and an input, each with variance one. The "
    "variances add to seven hundred sixty-eight, so the output's spread is the square root: twenty-seven point seven. "
    "Scale the weights by one over root n, and it's back to one.",
    # 5. Deep linear
    "Stack twenty such layers. With exactly that scale, the signal stays at size one. Use zero point eight times it, and "
    "it shrinks to one percent. Use one point two five, and it grows to eighty-seven. Each layer multiplies the size by "
    "the scale.",
    # 6. ReLU
    "ReLU zeroes half of each layer, which halves the variance. With one over root n, twenty ReLU layers leave a "
    "thousandth of the signal. Multiply the weights by root two, He initialisation, and it stays near one.",
    # 7. Defaults
    "PyTorch's default linear layer uses a smaller scale, one over root three n. Through twenty ReLU layers, the input "
    "fades and what's left is mostly the biases. That's one reason deep networks add normalisation layers.",
    # 8. Code
    "In code: draw the weights from a standard normal and multiply by the square root of two over n.",
    # 9. Outro
    "Next: maximum likelihood. Why training a language model means maximising the probability of the data.",
]
