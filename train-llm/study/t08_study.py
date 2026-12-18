"""Study guide content for Train Your Own LLM, episode 8: Scaling on a Budget.

Build:  python framework/study_guide.py train-llm t08
Every number comes from code/t08_scaling/fit.json or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 8",
    "title": "Scaling on a Budget",
    "tagline": "Bigger model, or more data? Our own scaling law",
    "duration": "2:12",
    "intro": """<p>Nine training runs, three model sizes times three data budgets, give our own scaling law. More
parameters and more data both lower the loss, but at equal compute the smaller model fed more data won. Fitting the
Chinchilla formula and our CPU's speed predicts the loss of a one-day run for any model size: the optimum is broad,
from about 20 to 50 million parameters, so we chose 22.5 million for the big run.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1, 5 and 7; the Deep Dive episode on scaling laws
goes further. Code: <code>code/t08_scaling</code> (about 4 hours).</div>""",
}

CONCEPTS = [
    {
        "title": "The grid and equal compute",
        "segment": (7.7, 60.2),
        "figures": [{"t": 26.5, "caption": "Nine runs: 4.3M, 8.8M and 14.8M parameters × 4.1M, 8.2M and 16.4M tokens."},
                    {"t": 40.5, "caption": "Bigger always helps at equal data; more data always helps at equal size."},
                    {"t": 59.5, "caption": "At ≈ 4 × 10¹⁴ operations: 2.17 (small, most data), 2.33, 2.60 (big, least "
                                           "data)."}],
        "body": [
            """<p>Each run trained a 4-layer model (widths 256, 384, 512) on 4.1M, 8.2M or 16.4M tokens with its own
full learning-rate schedule. Test loss falls with both size and data: from 3.00 (4.3M parameters, 4.1M tokens) to 1.91
(14.8M, 16.4M).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The fair question is what is best <i>for the same compute</i>, C ≈ 6ND. Three runs cost about
4 × 10¹⁴ operations: 4.3M parameters on 16.4M tokens (2.17), 8.8M on 8.2M (2.33), 14.8M on 4.1M (2.60). At this budget,
more data beat more parameters: the large model was data-starved at under one token per parameter.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Compare model sizes at equal compute, not at equal steps or
equal data.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is C = 6ND for 8.77M parameters and 8.19M tokens, in units of 10¹⁴? (one "
                                    "decimal)",
             "answer": "4.3.", "why": "6 × 8.77M × 8.19M = 4.31 × 10¹⁴.",
             "key": {"parts": [{"label": None, "value": 4.3, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "How many tokens per parameter did the 14.8M model see in its 4.1M-token run? (two "
                                    "decimals)",
             "answer": "About 0.28.", "why": "4.1 / 14.8.",
             "key": {"parts": [{"label": None, "value": 0.28, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Fitting the law",
        "segment": (60.2, 82.3),
        "figures": [{"t": 73.5, "caption": "L = E + A/N^α + B/D^β fits the nine runs with an average error of 0.024; "
                                           "α ≈ 0.37, β ≈ 0.35."},
                    {"t": 81.5, "caption": "On our CPU, 10× more parameters → 6.2× fewer tokens per second."}],
        "body": [
            """<p>The Chinchilla paper (Hoffmann et al., 2022) models loss as an irreducible floor plus one term that
shrinks with parameters and one that shrinks with data: L(N, D) = E + A/N^α + B/D^β. Fitted to our nine runs by least
squares it matches with an RMS error of 0.024, with α = 0.37 and β = 0.35: on this data, adding parameters and adding
tokens pay off at nearly the same rate. (With only nine points the floor E = 0.11 is poorly determined.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On a fixed machine, bigger models also read fewer tokens per second. A power-law fit to our runs gives
tokens/s ∝ N^−0.79: ten times more parameters, about 6.2 times fewer tokens per second.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A scaling law plus your hardware's speed turns "how big?"
into an optimisation you can compute.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With tokens/s ∝ N^−0.79, how many times fewer tokens per second does a model 10× "
                                    "larger read? (one decimal)",
             "answer": "6.2.", "why": "10^0.79 = 6.17.",
             "key": {"parts": [{"label": None, "value": 6.2, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“Our fit says parameters matter much more than data.”",
             "answer": "False.", "why": "α ≈ 0.37 and β ≈ 0.35 are almost equal.", "key": {"value": False}},
        ],
    },
    {
        "title": "Choosing the big run",
        "segment": (82.3, 132.3),
        "figures": [{"t": 104.5, "caption": "Predicted loss after one day vs model size: best 37.5M (1.04), nearly flat "
                                            "from 20M to 50M; extrapolated."},
                    {"t": 116.5, "caption": "Chosen: 22.5M parameters, 640 wide × 4 layers, ~1 day."},
                    {"t": 124.0, "caption": "The fit and the one-day prediction in code."}],
        "body": [
            """<p>For each model size, a day of training reads speed(N) × 86,400 tokens; plugging both into the fitted
law predicts the loss: 1.54 for 2M parameters, 1.17 for 8M, 1.08 for 16.5M, 1.04 for 37.5M (the minimum, at about 5
tokens per parameter) and 1.04 for 47.5M. The curve is almost flat between about 20M and 50M, and it extrapolates 10–20×
beyond the token counts we measured, so the exact optimum is not reliable.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>We picked 22.5M parameters (width 640, 4 layers, 10 heads; measured 2,980 tokens per second): in the flat
region, about 11 tokens per parameter in a day, and small enough to fine-tune quickly in episodes 12–13. Episode 10
compares the real result with the prediction.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>When the optimum is broad, choose the smaller end: it is
cheaper to use afterwards.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "At 2,980 tokens/s, how many million tokens does the 22.5M model read in 24 hours? "
                                    "(nearest whole number)",
             "answer": "About 257.", "why": "2,980 × 86,400 = 257.5M.",
             "key": {"parts": [{"label": None, "value": 257, "tol": 1, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Fit the law and pick the best size for a budget.",
             "code": """def law(p, N, D):
    E, A, B, a, b = p
    return E + A / N**a + B / D**b
p = least_squares(lambda p: law(p, N, D) - L, x0).x
best = min(sizes, key=lambda n: law(p, n, speed(n) * 86400))""",
             "answer": "fit.py: best 37.5M parameters for one day, with a flat region from about 20M to 50M.",
             "why": "fit.py fits the A and B terms on a log scale for stability."},
        ],
    },
]
