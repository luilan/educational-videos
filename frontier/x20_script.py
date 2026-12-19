"""The Frontier, episode 20 — Writing the Weights. One entry per narration section.

Paper: Mehta, Singh, Xu, Antonello, Flinker, Mesgarani, Bonner, Jojic, Gao, "Interpretable weight-space programming
builds transparent transformers and brain encoding models", arXiv 2611.18114 (13 Nov 2026); code and run logs:
github.com/csinva/weight-space-programming-autoresearch (MIT). Our numbers: code/x20_writing_the_weights (19 Dec 2026):
run/iterations.jsonl, million_check.json, rebuild/, baseline_*.json; the paper's logged runs for the same task are
summarised in paper_runs.json.
"""
TITLE = "Writing the Weights"
TAGLINE = "A transformer built by hand, no training"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "Every model on this channel was trained: gradient descent nudged its numbers until it worked. A November paper "
    "asks: what if an AI agent simply wrote the numbers, as code?",
    # 2. Method
    "Interpretable weight-space programming. An agent gets an empty transformer and a task. Training is forbidden. It "
    "writes every weight, sees one score on two hundred examples, and revises.",
    # 3. Paper results
    "On thirteen algorithmic tasks, all twenty-six Claude Opus runs reached a hundred percent on hidden tests, with a "
    "median smallest model of a hundred sixty-six parameters. Smaller agents needed tens of thousands.",
    # 4. Why
    "The point is reading: every weight is there on purpose. They built brain models this way too, and one readable "
    "model exposed a flaw in the data.",
    # 5. Our setup
    "So I tried it myself, as the agent. Their harness, their task: add two five-digit numbers.",
    # 6. Design
    "My idea: one attention head reads all the lower columns, weighted by place value. That gives the lower part of the "
    "sum as one number, so the carry is one threshold. A second head fetches the column's two digits; two tiny MLPs "
    "add the carry and wrap past ten.",
    # 7. First result
    "First attempt: two hundred out of two hundred. But a stress test found a failure: zero plus ninety-nine thousand "
    "nine hundred ninety-nine gave a leading one. Thirty-two bit rounding had invented a carry.",
    # 8. Compression
    "Seven attempts later: the same perfect score, from twelve thousand seven hundred parameters down to one thousand "
    "three hundred forty-eight, and a million random sums without a mistake.",
    # 9. Opus
    "Opus, in the paper's logs, went down to twenty-seven parameters. But its smallest models need sixty-four bit "
    "numbers: a thirty-two bit version scored half a percent.",
    # 10. Rebuild
    "Then the readability test. I described my model in two hundred words, and a fresh agent rebuilt it from the text "
    "alone: a hundred percent at the first try.",
    # 11. Backprop
    "And ordinary training? The default transformer, a hundred fifty-two thousand parameters, reached a hundred "
    "percent in ten minutes. Trained in my shape, one thousand three hundred forty-eight parameters, it got almost "
    "nothing right after an hour. The small solution exists; gradient descent didn't find it.",
    # 12. Caveats
    "One task, one agent, and addition is a textbook circuit. The paper says agents recombine known ideas, and deep "
    "models are still out of reach. But a model you can read line by line is a different kind of model.",
]
