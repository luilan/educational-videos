"""Train Your Own LLM, episode 8 — Scaling on a Budget. One entry per narration section.

Numbers come from code/t08_scaling (run.sh, fit.py; 17-18 Dec 2026). The law's form: Hoffmann et al. 2022 (Chinchilla).
"""
TITLE = "Scaling on a Budget"
TAGLINE = "Bigger model, or more data? Our own scaling law"
NEXT = "The Big Run"
SECTIONS = [
    # 1. Hook
    "For a fixed budget, should we train a bigger model, or the same model on more data? Instead of guessing, we "
    "measured our own scaling law.",
    # 2. Grid
    "Three model sizes, four, nine and fifteen million parameters, each trained on three budgets, four, eight and "
    "sixteen million tokens. Nine runs, about four hours.",
    # 3. Both help
    "More of either helps. At the same data, the bigger model always wins; at the same size, more data always wins. "
    "From three point zero for the smallest, shortest run, down to one point nine one for the biggest, longest.",
    # 4. Equal compute
    "Now compare runs that cost the same compute, about four times ten to the fourteen operations. Small model, sixteen "
    "million tokens: two point one seven. Medium, eight million: two point three three. Big, four million: two point six. "
    "At this budget, more data beats more parameters.",
    # 5. The law
    "We fit the Chinchilla formula: a floor, plus a term that shrinks with parameters, plus a term that shrinks with "
    "data. It matches our nine runs within about two hundredths on average, and the two terms shrink at almost the same rate.",
    # 6. Speed
    "One more ingredient: on our CPU, a model ten times bigger reads about six times fewer tokens per second.",
    # 7. One day
    "Put it together for one day of training. Two million parameters: predicted loss one point five four. Eight "
    "million: one point one seven. Sixteen million: one point zero eight. Thirty-seven million: one point zero four, the "
    "best, but the curve is almost flat from twenty to fifty million. And this extrapolates more than ten times beyond our data.",
    # 8. Decision
    "So we chose twenty-two and a half million parameters, six hundred forty wide, four layers: the middle of the flat "
    "region, and still quick to fine-tune later. It's training now, for about a day.",
    # 9. Code
    "In code: least squares on the nine losses, then evaluate the formula for each size at the tokens it can read in a "
    "day.",
    # 10. Outro
    "Next: the big run. Checkpoints, monitoring, and a day of training in four minutes.",
]
