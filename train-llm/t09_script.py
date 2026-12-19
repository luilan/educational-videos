"""Train Your Own LLM, episode 9 — The Big Run. One entry per narration section.

Numbers come from code/t09_big_run (run.sh → run_big.json; 18-19 Dec 2026) and code/t08_scaling/fit.json.
"""
TITLE = "The Big Run"
TAGLINE = "A day of training in two minutes"
NEXT = "Measuring It Honestly"
SECTIONS = [
    # 1. Hook
    "Everything so far was preparation. Now the real thing: our twenty-two and a half million parameter model, trained "
    "for a whole day.",
    # 2. Setup
    "Sixty-two thousand steps of four thousand ninety-six tokens: two hundred fifty-four million tokens, almost half our "
    "data, about eleven per parameter. A thousand warmup steps, then a slow cosine decay. And a checkpoint every thousand "
    "steps, so a crash costs about twenty minutes at most.",
    # 3. Monitoring
    "We watched two things: test loss every thousand steps, and a sample story every five thousand. And the speed. Alone "
    "on the machine, a step took one point four seconds. When I ran other jobs at the same time, two point three. Shared "
    "machines are slow machines.",
    # 4. Curve
    "The test loss: eight point four four at the start, one point nine three after five thousand steps, one point six "
    "three at twenty thousand, one point three six at the end. Still falling: more data would still help.",
    # 5. Early samples
    "The samples tell the same story. At step zero, word salad. At five thousand: once upon a time, in a small house, "
    "there was a mysterious cat named Tom. Tom liked to play outside with his friends.",
    # 6. Late samples
    "Later stories are longer and steadier, but not perfect. At forty-five thousand: a little bunny named Ben had a "
    "friend, a big bear named Ben. At the end: a mysterious big park, with many trees, flowers, and a pond with many "
    "fish.",
    # 7. Compare
    "For comparison, the forty-four-minute run of episode six ended at two point one one. A day of training brought us "
    "to one point three six.",
    # 8. Prediction
    "And the scaling law of episode eight predicted one point zero six for exactly this model and data. We got one point three six. Extrapolating "
    "fifteen times beyond your measurements is optimistic. Next episode, we measure quality properly.",
    # 9. Code
    "In code: every thousand steps, save the model, the optimiser and the random state together; on restart, load them "
    "and carry on from that step.",
    # 10. Outro
    "Next: measuring it honestly. Our model against GPT-2, and a test of its grammar.",
]
