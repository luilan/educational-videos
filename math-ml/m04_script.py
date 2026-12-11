"""Math for Machine Learning, Properly, episode 4 — The SVD. One entry per narration section.

Numbers come from code/m04_svd/svd.py (2x2 example; compressing GPT-2 small's MLP weights) and lora.py (full vs LoRA
fine-tuning of GPT-2 small on Shakespeare; 11 Dec 2026).
"""
TITLE = "The SVD"
TAGLINE = "Rotate, stretch, rotate, and the best way to shrink a matrix"
NEXT = "PCA"
SECTIONS = [
    # 1. Hook
    "Every matrix, square or not, does three simple things: a rotation, a stretch, and another rotation. That's the "
    "singular value decomposition, and it tells you the best way to shrink a matrix.",
    # 2. By hand
    "Take the matrix three, zero, four, five. Apply it to the unit circle and you get an ellipse. The SVD splits that "
    "into a turn, a stretch by six point seven one along one axis and two point two four along the other, and a "
    "second turn. Those stretch factors are the singular values.",
    # 3. Best rank k
    "To approximate a matrix with rank k, keep its k largest singular values and drop the rest. No rank k matrix comes "
    "closer, and the error is exactly the size of what you dropped. On one of GPT-2's MLP matrices, rank two hundred "
    "fifty-six leaves fifty-eight percent error; keeping random directions instead leaves eighty-two.",
    # 4. Weights aren't low rank
    "So can we shrink GPT-2? Cut every MLP matrix to rank two hundred fifty-six, forty-two percent of the parameters, "
    "and perplexity on Shakespeare goes from sixty to over two thousand. Even rank five hundred twelve gives four "
    "hundred. Trained weights are not low rank.",
    # 5. Fine-tuning
    "But changes to the weights can be. Fine-tune GPT-2 on Shakespeare, updating all one hundred twenty-four million "
    "weights: the loss on held-out lines falls from four point two nine to three point three nine.",
    # 6. LoRA
    "Lora freezes the weights and learns only a low-rank change: two thin matrices whose product is added on. With "
    "rank one, eighty-three thousand numbers, it gets eighty-seven percent of the improvement. With rank eight, "
    "ninety-two percent, from half a percent of the parameters.",
    # 7. Why
    "Why does that work? Take the SVD of the change the full fine-tune made to one matrix. Its top eight directions hold "
    "twenty-four percent of it. For the weight itself, they hold eight. The change lives in a few directions.",
    # 8. Code
    "In code: one call gives U, S and V. Multiply back only the first k columns for the best rank k matrix. And Lora's "
    "forward pass adds x times A times B.",
    # 9. Outro
    "Next: PCA. The SVD pointed at data, to find the directions where it varies most.",
]
