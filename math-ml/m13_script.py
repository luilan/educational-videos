"""Math for Machine Learning, Properly, episode 13 — Bayes' Rule. One entry per narration section.

Numbers come from code/m13_bayes/bayes.py (a coin; character bigrams of Tiny Shakespeare; ridge regression on GPT-2's
embeddings; 11 Dec 2026).
"""
TITLE = "Bayes' Rule"
TAGLINE = "Priors, posteriors, and why weight decay is a prior"
NEXT = "High Dimensions"
SECTIONS = [
    # 1. Hook
    "Maximum likelihood trusts the data completely. Bayes' rule also weighs what you believed beforehand. That fixes "
    "the zero problem, and it explains weight decay.",
    # 2. Rule
    "The rule: the posterior is proportional to the prior times the likelihood. What you believe after the data equals "
    "what you believed before, reweighted by how well each possibility explains what you saw.",
    # 3. Coin
    "A coin lands heads three times out of three. Maximum likelihood says the probability of heads is one: tails is "
    "impossible. Start instead from a prior that coins are roughly fair, and the most probable value after the data is "
    "zero point eight. Still leaning heads, but tails stays possible.",
    # 4. Bigrams
    "For the Shakespeare character model, a prior of the right shape turns into add-alpha smoothing. With alpha zero "
    "point zero zero one, the held-out loss is two point four nine one. Around one, it's two point four eight two. At "
    "five, two point four eight eight. Too weak a prior overfits; too strong drowns the data.",
    # 5. Gaussian prior
    "Now a prior on a model's weights: a bell curve centred on zero, so small weights are more likely. Its log is "
    "minus a constant times the squared weights. So the most probable weights minimise the loss plus lambda times the "
    "squared weights. That's weight decay.",
    # 6. Test
    "Test it. Predict each GPT-2 token's length from its embedding, from only a thousand examples, with seven hundred "
    "sixty-eight weights. With no prior, the training error is zero point two nine, but the test error is eight point "
    "one nine: barely better than guessing the average. With lambda zero point zero one, the test error drops to three "
    "point six five, and the weights shrink from three hundred seventy-eight to nine.",
    # 7. Too much
    "Too strong a prior, lambda one, and the test error is back to eight point one nine. And gradient descent with "
    "weight decay lands on exactly the same weights as the Bayesian formula.",
    # 8. Code
    "In code: one linear solve with lambda added to the diagonal, or a gradient step with lambda times w added.",
    # 9. Outro
    "Next: high dimensions. Why random vectors in high dimensions are almost always at right angles.",
]
