"""Evaluating LLMs, Hands-On, episode 2 — Error Bars. One entry per narration section.

Every number comes from code/e02_error_bars (seeds.py, error_bars.py; 2026-12-03), on episode 1's outputs.
"""
TITLE = "Error Bars"
TAGLINE = "Two hundred questions give a number. How sure can we be of it?"
NEXT = "The Prompt Changes the Score"
SECTIONS = [
    # 1. Hook
    "Last time, with three examples in the prompt, greedy decoding scored sixty-two percent and sampling fifty-nine and "
    "a half. Is sampling really worse, or is that noise?",
    # 2. A score is an estimate
    "Two hundred questions are a sample of all the questions we could have asked. So sixty-two percent is an "
    "estimate, with a standard error of about three and a half points. The ninety-five percent interval runs from "
    "fifty-five to sixty-nine.",
    # 3. Bootstrap
    "The bootstrap gets the same answer without a formula: draw two hundred questions from our two hundred, with "
    "replacement, ten thousand times, and look at the spread of the scores.",
    # 4. Paired comparison
    "Now compare. The two runs answered the same questions, so compare them question by question. Greedy alone got "
    "eleven right, sampling alone got six. A difference that small happens by chance a third of the time. Not "
    "evidence.",
    # 5. Real difference
    "Compare that with no examples against three: five questions against fifty-nine. That difference is real.",
    # 6. Seeds
    "There's a second source of noise: sampling itself. The same setup, run with ten different seeds, scores anywhere "
    "from twenty-nine to thirty-five percent. One run is one draw.",
    # 7. How many questions
    "How many questions would we need? For plus or minus five points, about three hundred and sixty. For plus or minus "
    "one point, about nine thousand.",
    # 8. Wrong order
    "With small benchmarks, rankings flip. Between two setups two and a half points apart, a fifty-question benchmark "
    "picks the wrong winner nineteen percent of the time.",
    # 9. Lesson
    "So give every score an interval, compare setups on the same questions, and rerun anything that samples.",
    # 10. Code
    "In code: the bootstrap, in three lines.",
    # 11. Next
    "Next: we keep the questions and change only the wording of the prompt.",
]
