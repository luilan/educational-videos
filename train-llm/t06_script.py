"""Train Your Own LLM, episode 6 — The First Training Run. One entry per narration section.

Numbers come from code/t06_first_run (run.sh: run_overfit.json, run_first.json; 17 Dec 2026).
"""
TITLE = "The First Training Run"
TAGLINE = "Three sanity checks, then forty-four minutes of learning"
NEXT = "When Training Goes Wrong"
SECTIONS = [
    # 1. Hook
    "Before a long, expensive run, prove that training works at all. Three quick checks, then the real thing.",
    # 2. Starting loss
    "Check one: the starting loss. A random model should spread its bets evenly over all four thousand and ninety-six "
    "tokens. That's a loss of the log of four thousand ninety-six: eight point three two. Ours starts at eight point "
    "four. Close enough.",
    # 3. Overfit one batch
    "Check two: train on one single batch, sixteen pieces of text, over and over. The loss on it should fall to almost "
    "zero, and it does: zero point zero zero zero four after three hundred steps. The model and the loop can learn. "
    "Meanwhile the test loss rose from eight point four to nine point five. Memorising isn't learning.",
    # 4. Setup
    "Now the real run. Twelve million parameters, three hundred eighty-four wide, six layers. AdamW, a learning rate "
    "warmed up over a hundred steps then slowly decayed, gradients clipped at one. Three thousand steps: twelve million "
    "tokens, forty-four minutes.",
    # 5. Curve
    "The test loss falls fast, then slowly: eight point four at the start, three point one after five hundred steps, "
    "two point seven at a thousand, two point one at the end.",
    # 6. Early samples
    "And the samples show it. At step zero: random words. At step two hundred fifty: once upon a time, little boy named "
    "Tim. Tim and went to go outside. At five hundred, the grammar is mostly right.",
    # 7. Late samples
    "At step three thousand: once upon a time, in a nice little house, there lived a kind girl named Sue. She loved to "
    "play with her toy car. A real story, with small slips.",
    # 8. Gradient norm
    "One more thing to watch: the size of the gradient. It hovers around one, so clipping is cutting in on many steps. "
    "Fine for now, but a sign that the learning rate matters. Next episode, we break it on purpose.",
    # 9. Code
    "In code: one step is a batch, a forward pass, a backward pass, clipping, and an optimiser step, with the learning "
    "rate set from the schedule.",
    # 10. Outro
    "Next: when training goes wrong. Five ways to break a run, and how to spot each one.",
]
