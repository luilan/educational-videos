"""Evaluating LLMs, Hands-On, episode 1 — What Is an Eval? One entry per narration section.

Every number comes from code/e01_what_is_an_eval (make_bench.py, run_eval.py; 2026-12-03).
"""
TITLE = "What Is an Eval?"
TAGLINE = "One model, one benchmark, scores from 0 to 97 percent"
NEXT = "Error Bars"
SECTIONS = [
    # 1. Hook
    "A benchmark score looks like a fact about a model. Here is one model, on one set of two hundred questions, "
    "scoring anywhere from zero to ninety-seven percent. Which number is the model's?",
    # 2. The benchmark
    "We wrote the questions ourselves: two hundred arithmetic word problems, from four templates, so we know every "
    "answer and no model can have seen them. The model is Kwen, half a billion parameters.",
    # 3. An eval is a pipeline
    "An eval is not just questions. It's a prompt, a decoding rule, a token limit, a way to read the answer, and a way "
    "to score it. Change any one, and the number changes.",
    # 4. The prompt
    "The prompt first. Ask for just the number: thirty-five percent. Show three solved examples first: sixty-two. Ask "
    "it to think step by step: ninety-seven.",
    # 5. The token limit
    "The token limit. Step by step needs room. Cut it at twenty-four tokens, and it never reaches the answer: zero.",
    # 6. Reading the answer
    "Reading the answer. We asked for a line starting with Answer. The model mostly put its answer in a box instead. "
    "Score only the line we asked for: about twenty percent. Take the last number it wrote: ninety-seven.",
    # 7. Decoding
    "And decoding: sampling at temperature zero point seven instead of always taking the likeliest token costs a few "
    "points, here thirty-five down to thirty-three and a half.",
    # 8. Lesson
    "Every one of these choices is reasonable, and each one moves the score. A number belongs to the whole setup, "
    "not to the model. Report every choice, and compare models only under the same ones.",
    # 9. Code
    "In code: the same output, read three ways.",
    # 10. Next
    "Next: two hundred questions give a number. How sure can we be of it?",
]
