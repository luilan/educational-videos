"""Train Your Own LLM, episode 10 — Measuring It Honestly. One entry per narration section.

Numbers come from code/t10_measuring (measure.py → measure.json, measure_t06model.json; details.py → details.json;
19 Dec 2026).
"""
TITLE = "Measuring It Honestly"
TAGLINE = "Why one number is never enough"
NEXT = "What It Learned, and What It Didn't"
SECTIONS = [
    # 1. Hook
    "Our model ended at a test loss of one point three six. Is that good? On its own, a number means nothing. Today we "
    "compare it with a real model, and test something the loss cannot show.",
    # 2. Perplexity
    "Loss is measured per token. Raise e to the loss and you get perplexity. On three hundred test stories, ours is "
    "three point three: at each step, the model is as unsure as if it were choosing between about three tokens.",
    # 3. Per character
    "But models cut text into different tokens. GPT-2 has fifty thousand pieces, we have four thousand. So to compare, "
    "divide the loss of the whole story by its number of characters: the same text, the same denominator.",
    # 4. Result
    "On the same three hundred stories, never seen in training, our model needs zero point four three bits per "
    "character. GPT-2 small, with a hundred and twenty-four million parameters, needs zero point eight seven. Our "
    "forty-four-minute model from episode six needed zero point six nine.",
    # 5. Caveat
    "So we beat GPT-2? No. GPT-2 learned from a large slice of the web and never saw these stories. We trained on "
    "exactly this kind of text. A specialist wins at home.",
    # 6. Grammar test
    "So we need a second number. Two hundred forty minimal pairs: a correct and a wrong sentence that differ in one "
    "place. A model passes if it gives the correct one the higher probability. Four kinds: agreement, pronouns, "
    "an apple versus a apple, and past tense.",
    # 7. Grammar results
    "GPT-2 gets all of them right. Ours gets ninety-six percent: perfect on pronouns and past tense, ninety-two on "
    "agreement, ninety-three on the article before a noun. The episode six model managed only seventy on agreement.",
    # 8. Failures
    "The mistakes are telling. It preferred a owl to an owl, a umbrella to an umbrella, and the little cats sings, with an s. Rare words, and plural subjects, which simple "
    "stories rarely use.",
    # 9. Error bars
    "And with sixty pairs per kind, each percentage is uncertain by a few points. Ninety-two against ninety-three "
    "means nothing. Seventy against ninety-two is real.",
    # 10. Code
    "In code: score both sentences with the model, and compare their total loss.",
    # 11. Outro
    "Next: what it learned, and what it didn't. Does it keep its characters straight, and how much does it copy?",
]
