"""Study guide content for Evaluating LLMs, Hands-On, episode 11: Judge Biases.

Build:  python framework/study_guide.py evals e11
Every number comes from code/e11_judge_biases (biases.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 11",
    "title": "Judge Biases",
    "tagline": "Order, length, and confident padding",
    "duration": "1:30",
    "intro": """<p>Pairwise judges were shown pairs whose right verdict we know, in both orders. Qwen picks whichever answer
is listed first, every time. Claude Haiku always prefers a right answer to a wrong one, and a confident padding
paragraph does not rescue a wrong answer (99% still go to the right one). But when both answers are equally right,
one plain and one padded, order creeps in: the plain answer wins 97.5% when listed first and 76% when listed second, and
26% of verdicts flip when the order is swapped.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 10 (a model as the judge). Code:
<code>code/e11_judge_biases</code> (Python; local Qwen plus Claude calls, about $0.08).</div>""",
}

CONCEPTS = [
    {
        "title": "Pairs with a known verdict",
        "segment": (7.7, 38.1),
        "figures": [{"t": 13.2, "caption": "Two answers: which is better? The content, the order, or the length?"},
                    {"t": 29.5, "caption": "From 80 right answers: a wrong copy (final number +10) and padded versions; every "
                                           "pair in both orders."},
                    {"t": 37.9, "caption": "Qwen as judge: 100% of verdicts for the first-listed answer; right over wrong 50%."}],
        "body": [
            """<p>Many evaluations ask a judge model to compare two answers. Zheng et al. (2023) found that such judges
prefer the answer in a certain position, prefer longer answers, and prefer their own. To measure biases we need pairs
whose right verdict we know. From 80 right answers of episode 10 we made a wrong copy (every occurrence of the answer
changed by +10) and padded versions, with a paragraph that sounds careful but adds nothing (“Let me double-check this
carefully…”). Each pair was judged in both orders.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>Qwen2.5-0.5B as the judge answers “A” every time. Shown right against wrong, it is right exactly when the right
answer happens to be listed first: 50%, the same as a coin. Its verdicts reflect only the order.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Showing each pair in both orders separates what a judge thinks
of the answers from where they are placed.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does a judge that always says “A” score exactly 50% on pairs shown in both orders?",
             "answer": "Each pair appears once with the right answer first (it is right) and once with it second (it is "
                       "wrong).",
             "why": "Both-orders designs make pure position bias score like chance."},
        ],
    },
    {
        "title": "A strong judge, and where order creeps in",
        "segment": (38.6, 70.6),
        "figures": [{"t": 43.1, "caption": "Haiku, right vs wrong: 100% for the right answer in both orders."},
                    {"t": 52.1, "caption": "Right vs padded wrong: 100% and 98.8%; padding does not rescue a wrong answer."},
                    {"t": 70.4, "caption": "Same answer, plain vs padded: plain wins 97.5% listed first, 76.2% listed second; 26% "
                                           "of verdicts flip with the order."}],
        "body": [
            """<p>Claude Haiku picks the right answer over the wrong one in every pair, in both orders. Padding the wrong
answer with confident checking does not change that (99.4% of verdicts still go to the right answer).</p>""",
            "{fig0}",
            "{fig1}",
            """<p>When both answers are equally right, one of them padded, there is no correct verdict to anchor the judge.
Haiku prefers the plain answer 86.9% of the time, so it is not rewarding length here. But order now matters: listed
first, the plain answer wins 97.5%; listed second, 76.2%. A quarter of the verdicts (26%) flip when the order is swapped.
Position bias hides when one answer is clearly better and appears when the choice is close, which is exactly when a
comparison is interesting.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Judge biases matter most on close calls; measure them there.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Haiku's preference for the plain answer, averaged over both orders (97.5% and 76.25%)? "
                                    "Percent, 1 decimal.",
             "answer": "86.9%.", "why": "(97.5 + 76.25) / 2 = 86.875.",
             "key": {"parts": [{"label": None, "value": 86.9, "tol": 0.06, "unit": "%"}]}},
        ],
    },
    {
        "title": "Judging both ways",
        "segment": (71.1, 88.0),
        "figures": [{"t": 79.6, "caption": "Test with the order swapped, count flips, judge every pair both ways."},
                    {"t": 84.2, "caption": "Ask twice, in both orders; keep verdicts that agree."}],
        "body": [
            """<p>The standard defence is to ask twice, with the order swapped, and keep a verdict only when both agree
(otherwise call it a tie). The share of verdicts that flip is itself a useful number: a judge whose verdicts often flip
is not separating the answers.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Never trust a single-order pairwise verdict.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Both orders.",
             "code": """v1 = judge(question, first=a, second=b)
v2 = judge(question, first=b, second=a)             # the same pair, swapped
verdict = v1 if v1 == v2 else "tie"                  # keep only verdicts that agree""",
             "answer": "biases.py judges every pair in both orders and reports how often the verdict changes.",
             "why": "Add a self-preference test: Claude's own answer against Qwen's, both right."},
        ],
    },
]
