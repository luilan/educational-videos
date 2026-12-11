"""Math for Machine Learning, Properly, episode 12 — Maximum Likelihood. One entry per narration section.

Numbers come from code/m12_maximum_likelihood/ml.py (coin; character bigrams of Tiny Shakespeare; GPT-2 small;
11 Dec 2026).
"""
TITLE = "Maximum Likelihood"
TAGLINE = "Training means making the data as probable as possible"
NEXT = "Bayes' Rule"
SECTIONS = [
    # 1. Hook
    "What does training a language model actually optimise? One idea: make the training text as probable as possible. "
    "That's maximum likelihood, and the cross-entropy loss falls straight out of it.",
    # 2. Coin
    "A coin lands heads seven times in ten. If heads has probability p, this exact sequence has probability p to the "
    "seven times one minus p cubed. At p equals zero point five that's about one in a thousand; at zero point seven, "
    "more than twice as likely. The peak is at zero point seven: the fraction you saw.",
    # 3. Logs
    "Products of many small probabilities quickly round to zero, so take logs: the product becomes a sum. Maximising the "
    "log-likelihood is the same as minimising the average negative log probability. That's exactly the cross-entropy "
    "loss.",
    # 4. Counting
    "Now Shakespeare, one character at a time. Sixty-five characters, a million pairs. The maximum likelihood answer is "
    "just counting: after t, the next character is h thirty-four percent of the time. The loss is two point four five.",
    # 5. Gradient descent
    "Or train it: a sixty-five by sixty-five table of numbers, softmax, cross-entropy, gradient descent. It reaches the "
    "same loss, two point four five, and the same probabilities, within three ten-thousandths. Training and counting "
    "find the same answer.",
    # 6. Zeros
    "But maximum likelihood has a weakness. A pair it never saw gets probability zero. In the held-out text, a hundred "
    "eighty-seven pairs never appeared in training, so the loss is infinite. Add one to every count, and the held-out "
    "loss is two point four eight.",
    # 7. GPT-2
    "GPT-2 is trained the same way. Its reported loss on Shakespeare is four point one two eight, and averaging minus "
    "log p of each real next token by hand gives exactly the same number.",
    # 8. Code
    "In code: counts divided by row totals give the maximum likelihood table, and the loss is the count-weighted "
    "negative log probability.",
    # 9. Outro
    "Next: Bayes' rule. Adding a prior fixes the zeros, and it turns out weight decay is a prior too.",
]
