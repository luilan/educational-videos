"""Interpretability, Hands-On, episode 6 — Superposition in a Toy Model. One entry per narration section.

Every number comes from code/i06_superposition (toy.py; 2026-12-02).
"""
TITLE = "Superposition in a Toy Model"
TAGLINE = "More features than dimensions"
NEXT = "Training a Sparse Autoencoder"
SECTIONS = [
    # 1. Hook
    "Neurons are hard to read because many respond to several unrelated things. One explanation: superposition. A "
    "network can store more features than it has dimensions, if the features are rarely active at the same time.",
    # 2. Toy model
    "The toy model, from Anthropic in 2022: five features squeezed into two numbers by a matrix, then unpacked by its "
    "transpose, a bias and a ReLU. Some features matter more than others. Sparsity is the chance that a feature is "
    "zero.",
    # 3. Dense
    "With dense features, sparsity zero, the model keeps the two most important features, at right angles, and drops "
    "the other three. Like principal components.",
    # 4. Antipodal
    "At sparsity zero point seven, it fits four: two pairs of features pointing in opposite directions, the pairs at "
    "right angles. A feature pointing the other way comes out negative, and the ReLU cuts it off.",
    # 5. Pentagon
    "At zero point nine seven, all five fit, about seventy-two degrees apart: a pentagon. The biases turn negative, to "
    "filter out the small overlaps between neighbours.",
    # 6. Twenty in five
    "With twenty features in five dimensions: dense, one feature per dimension. As features get sparser: two, then two "
    "point four per dimension.",
    # 7. Lesson
    "So directions in a network need not match features one to one. Sparse features can share dimensions, at the cost "
    "of small interference, which the nonlinearity cleans up. It is one reason single neurons can look like a mixture.",
    # 8. Code
    "In code: compress with W, decompress with W transposed, add a bias, and apply a ReLU.",
    # 9. Next
    "Next: a sparse autoencoder, to pull features out of a real model.",
]
