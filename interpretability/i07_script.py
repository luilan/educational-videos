"""Interpretability, Hands-On, episode 7 — Training a Sparse Autoencoder. One entry per narration section.

Every number comes from code/i07_sparse_autoencoder (sae.py, build_corpus.py; 2026-12-02).
"""
TITLE = "Training a Sparse Autoencoder"
TAGLINE = "Unpack superposition into a dictionary of features"
NEXT = "Reading the Features"
SECTIONS = [
    # 1. Hook
    "Superposition means a model's directions don't line up with its features. A sparse autoencoder tries to unpack "
    "them: learn a large dictionary of directions, so that each token is built from just a few.",
    # 2. Setup
    "We record Kwen's residual stream after layer twelve, eight hundred and ninety-six numbers per token, on a hundred "
    "and forty-four thousand tokens of our own narration and study guides. The autoencoder has four thousand and "
    "ninety-six features. Its loss: reconstruct the activation, plus a penalty on how much the features fire.",
    # 3. Trade-off
    "The penalty sets the trade-off. Small: two hundred and fifty-one features per token, and eighty-three percent of the "
    "variance explained. Middle: thirty-six features, seventy percent. Large: under five features, thirty-nine percent, "
    "and almost half of the dictionary never fires.",
    # 4. Splice
    "Reconstruction isn't the real test. Put the reconstruction back into the model, and measure next-token loss. "
    "Original: four point oh nine. Layer twelve replaced by its average: seven point nine five. The middle autoencoder: "
    "four point one three. It closes ninety-nine percent of that gap.",
    # 5. Too good
    "The small-penalty autoencoder scores four point oh three: better than the model itself. It was trained on this "
    "kind of text, so on held-out text of the same kind it helps a little. A score above one hundred percent is a "
    "warning sign, not a win.",
    # 6. Features
    "And the features? Many read like concepts: one fires on digit after two or three. One on input. One on dozens, "
    "hundreds and thousands. One on the equals sign after a Greek letter. All but four of the four thousand ninety-six "
    "fire somewhere.",
    # 7. Lesson
    "So a sparse autoencoder turns activations into a sparse list of candidate features. Choose the penalty by the "
    "trade-off, test it inside the model, and remember: our text is narrow, so are the features.",
    # 8. Code
    "In code: encode with a ReLU, decode with unit-length directions, and add an L1 penalty.",
    # 9. Next
    "Next: reading the features. Do the labels we give them predict when they fire?",
]
