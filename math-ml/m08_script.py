"""Math for Machine Learning, Properly, episode 8 — Momentum and Adam. One entry per narration section.

Numbers come from code/m08_momentum_adam/opt.py (a quadratic bowl; Adam by hand vs PyTorch; a character model on Tiny
Shakespeare; 11 Dec 2026).
"""
TITLE = "Momentum and Adam"
TAGLINE = "Averaging gradients, and a step size for every weight"
NEXT = "Curvature and the Hessian"
SECTIONS = [
    # 1. Hook
    "Plain gradient descent zigzags across a narrow valley and crawls along it. Two fixes are used almost everywhere: "
    "momentum and Adam.",
    # 2. Momentum
    "Momentum keeps a running sum of past gradients and steps along that. Across the valley the gradients flip sign "
    "every step, so they cancel. Along the valley they point the same way, so they add up.",
    # 3. Bowl numbers
    "On a bowl with condition number one hundred, plain gradient descent with its best step needs three hundred "
    "forty-six steps. Momentum with its best settings needs fifty-six: six times faster. But the popular choice, beta "
    "zero point nine with a small step, takes five hundred ninety-eight. Settings matter.",
    # 4. Adam
    "Adam goes further: a step size for every weight. It keeps a running average of each gradient, and of its square, "
    "and divides one by the square root of the other. A weight with huge gradients and one with tiny gradients both "
    "move about the learning rate per step. On the same bowl: a hundred twenty-two steps.",
    # 5. Bias correction
    "Both averages start at zero, so early on they're too small. Adam divides by one minus beta to the power t to "
    "correct that. The result: on the very first step, every single weight moves by exactly the learning rate.",
    # 6. By hand
    "Written out by hand in a few lines, Adam matches PyTorch's after two hundred steps, to five decimal places.",
    # 7. Real task
    "On a real task, a character model of Shakespeare, three hundred steps, each optimiser at its best learning rate: "
    "plain gradient descent reaches two point two two, Adam two point two zero, momentum two point one five. No "
    "optimiser always wins, and the learning rate matters as much as the choice.",
    # 8. Code
    "In code: update the two averages, correct them, and step by m hat over the square root of v hat.",
    # 9. Outro
    "Next: curvature and the Hessian. How to measure how sharp the loss is, without building a giant matrix.",
]
