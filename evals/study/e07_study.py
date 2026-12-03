"""Study guide content for Evaluating LLMs, Hands-On, episode 7: Easy, Hard, and Useless Questions.

Build:  python framework/study_guide.py evals e07
Every number comes from code/e07_item_difficulty (items.py; 2026-12-03), on the runs of episodes 1, 3 and 4.
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 7",
    "title": "Easy, Hard, and Useless Questions",
    "tagline": "Which questions actually tell models apart?",
    "duration": "1:46",
    "intro": """<p>Across 25 setups run in this series, 9 of our 200 questions are answered by every setup and 58
are answered by almost all or almost none. Dropping those 58 leaves the ranking of the setups exactly the same. But
shrinking the benchmark to the 50 most discriminating questions backfires: they are mostly two-step problems, with no
multiplications, and rank the setups worse than 50 random questions (0.83 against 0.94; on setups not used to choose
them, 0.68 against 0.97). Choosing the best questions of each kind keeps the ranking.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–4 (the runs analysed here). Code:
<code>code/e07_item_difficulty</code> (Python, seconds).</div>""",
}

CONCEPTS = [
    {
        "title": "Difficulty and discrimination",
        "segment": (7.7, 50.8),
        "figures": [{"t": 15.7, "caption": "A question every one of the 25 setups gets right tells us nothing about which is "
                                           "better."},
                    {"t": 27.5, "caption": "25 setups × 200 questions; green = right."},
                    {"t": 41.1, "caption": "Difficulty: 9 questions all right, 46 ≥ 90%, 12 ≤ 10%; multiplications easy "
                                           "(90%), two steps hard (15%)."},
                    {"t": 50.6, "caption": "Discrimination: correlation between a question and the score on all the others."}],
        "body": [
            """<p>Every run in this series so far, a model with a way of prompting it, is a <b>setup</b>; 25 of them
answer at least 5% of the questions. Together they give a table of right and wrong answers, one row per setup, one
column per question. Classical test theory describes each question with two numbers.</p>""",
            "{fig0}",
            "{fig1}",
            """<p><b>Difficulty</b> is the share of setups that get the question right. Nine questions are answered by
all 25 setups, 46 by at least 90% of them, 12 by at most 10%. Multiplication problems are easy (90% on average), two-step
problems hard (15%).</p>""",
            "{fig2}",
            """<p><b>Discrimination</b> asks whether strong setups get the question right and weak ones wrong: the
correlation between right/wrong on this question and each setup's score on the other 199. A question everyone gets
right has no variation and cannot discriminate.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>A question is useful for comparing models only if some get it
right and some do not, in line with their overall strength.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why can a question that every setup answers correctly not discriminate?",
             "answer": "Its column has no variation, so it adds the same point to every setup and cannot change their "
                       "order.",
             "why": "The correlation with the rest is undefined (we set it to 0)."},
        ],
    },
    {
        "title": "A smaller benchmark",
        "segment": (51.3, 84.0),
        "figures": [{"t": 61.5, "caption": "Dropping the 58 near-always or near-never questions: the 142 left rank the 25 "
                                           "setups exactly as all 200 (Spearman 1.00)."},
                    {"t": 77.8, "caption": "The 50 most discriminating: 28 two-step, 0 multiplication; rank worse than "
                                           "random 50 (0.83 vs 0.94; held out 0.68 vs 0.97)."},
                    {"t": 83.8, "caption": "The best 12–13 of each kind: 0.98, and 1.00 on held-out setups."}],
        "body": [
            """<p>Dropping the 58 questions that at least 90% or at most 10% of setups answer leaves 142, which rank the
25 setups in exactly the same order as the full 200 (Spearman correlation 1.00). Those 58 questions cost compute and
say nothing about the ranking.</p>""",
            "{fig0}",
            """<p>Going further, keeping only the 50 most discriminating questions, backfires. They are 28 two-step
problems, 16 one-step, 6 distractors and no multiplications, so they measure something narrower. They rank the setups
less like the full benchmark (0.83) than random sets of 50 do (0.94 on average). The selection was also made on the
same setups it was judged on, which flatters it; choosing on episode 3's setups and judging on the others gives 0.68,
against 0.97 for random sets.</p>""",
            "{fig1}",
            """<p>Choosing the best 12 or 13 questions of each kind keeps the mix and the ranking: 0.98, and 1.00 on held-out
setups.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Prune what never varies; keep the mix of what remains; check a
pruned benchmark on setups it was not chosen on.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of the 200 questions can be dropped without changing the ranking (58)? "
                                    "Percent.",
             "answer": "29%.", "why": "58 / 200 = 0.29.",
             "key": {"parts": [{"label": None, "value": 29, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "Choosing changes what is measured",
        "segment": (84.5, 104.7),
        "figures": [{"t": 96.7, "caption": "Prune the useless, keep the mix, check on setups not used to choose."},
                    {"t": 100.4, "caption": "A question's discrimination in one line."}],
        "body": [
            """<p>Selecting questions by a statistic is a choice about what the benchmark measures. Here the most
discriminating questions were the hardest kind, and a benchmark made only of them rewards setups that are good at that
kind. The same happens when benchmarks are filtered to the questions current models fail: the remaining questions can
be unrepresentative of what the benchmark claims to test.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Any selection of questions should be validated on models or
setups that played no part in it.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Discrimination.",
             "code": """right = matrix[q]                                   # 0/1 for every setup
rest  = matrix.sum(axis=0) - right                  # each setup's score on the other questions
discrimination = np.corrcoef(right, rest)[0, 1]""",
             "answer": "items.py computes difficulty and discrimination for every question and tests the subsets.",
             "why": "Fit a two-parameter IRT model instead and compare its discrimination with the correlation."},
        ],
    },
]
