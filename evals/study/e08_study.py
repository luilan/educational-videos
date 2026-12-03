"""Study guide content for Evaluating LLMs, Hands-On, episode 8: Overfitting the Benchmark.

Build:  python framework/study_guide.py evals e08
Every number comes from code/e08_overfitting (overfit.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 8",
    "title": "Overfitting the Benchmark",
    "tagline": "Choose by the test score, and the test score lies",
    "duration": "1:34",
    "intro": """<p>Forty reasonable prompts score between 54% and 68% on 100 test questions. The best one, at 68%, scores
59% on 200 fresh questions from the same templates, about the same as the average prompt. Test and fresh scores barely
correlate (0.20): most of the spread was noise, and choosing the maximum picked the luckiest draw. The more prompts we
choose from, the more the test overstates: by 3 points for one, 7 for the best of ten, 9 for the best of forty.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 2 (error bars) and 3 (prompts). Code:
<code>code/e08_overfitting</code> (Python with PyTorch and transformers; one to two hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Choosing on the test",
        "segment": (7.7, 46.2),
        "figures": [{"t": 14.8, "caption": "Try many prompts, keep the best test score, report it."},
                    {"t": 30.1, "caption": "40 prompts (5 instructions × 8 sets of examples); 100 test questions, 200 fresh."},
                    {"t": 37.3, "caption": "Test scores of the 40 prompts: 54% to 68%."},
                    {"t": 46.0, "caption": "The best on the test (68%) scores 59% on fresh questions; the average prompt 58.0%."}],
        "body": [
            """<p>Prompts, hyperparameters and checkpoints are often chosen by trying several and keeping the one with the
best score on the benchmark, and then that same score is reported. This is <b>adaptive overfitting</b>: the choice
adapts to the particular questions of the test, including their noise.</p>""",
            "{fig0}",
            """<p>We made 40 reasonable prompts for Qwen: five instructions (“Answer with just the number.”, “Give only the
final number.”, …) times eight sets of three solved examples. Each was scored on 100 test questions, the set we
choose on, and on 200 fresh questions from the same templates, standing in for the questions the chosen prompt will
meet later.</p>""",
            "{fig1}",
            """<p>On the test the prompts range from 54% to 68%, as if some were much better than others. The best scores 68%
on the test and 59% on the fresh questions, about the same as the average prompt (58.0%).</p>""",
            "{fig2}",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>A score used to make a choice is no longer an unbiased estimate of
the chosen option's performance.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is the best of 40 noisy scores biased upward even if all prompts are equally good?",
             "answer": "The maximum of many noisy estimates picks the one whose noise happened to be largest and positive.",
             "why": "Selection turns noise into apparent quality."},
        ],
    },
    {
        "title": "Noise, and the cost of trying",
        "segment": (46.7, 73.4),
        "figures": [{"t": 61.3, "caption": "Test and fresh scores of the 40 prompts: correlation 0.20; each test score ± about "
                                           "10 points."},
                    {"t": 73.2, "caption": "Best of k on the test: the gap to fresh questions grows from 3 points (k = 1) to 7 "
                                           "(k = 10) and 9 (k = 40)."}],
        "body": [
            """<p>Across the 40 prompts, the test score barely predicts the fresh score: the correlation is 0.20. With 100
questions, a score of 60% is uncertain by about ±10 points (episode 2), larger than most real differences between
these prompts, so most of the 14-point spread on the test was noise.</p>""",
            "{fig0}",
            """<p>Simulating the choice among k prompts (2,000 random subsets for each k) shows the price of trying. With one
prompt, the test overstates the fresh score by 2.6 points, the plain difference between the two question sets. Choosing
the best of 10 overstates by 7.2 points, the best of 40 by 9.0: the extra is selection.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The more options are compared on one test, the more its best score
overstates.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many extra points of overstatement does choosing the best of 40 add over choosing one "
                                    "(9.0 vs 2.6)?",
             "answer": "6.4.", "why": "9.0 − 2.6 = 6.4 points of selection.",
             "key": {"parts": [{"label": None, "value": 6.4, "tol": 0.05, "unit": None}]}},
        ],
    },
    {
        "title": "Validation and test",
        "segment": (73.9, 92.0),
        "figures": [{"t": 82.6, "caption": "Choose on a validation set; look at the test once; report how many things were "
                                           "tried."},
                    {"t": 86.6, "caption": "The best of k, and its score on fresh questions."}],
        "body": [
            """<p>The remedy is old: split the questions. Make every choice on a <b>validation</b> set, then measure the final
choice once on a <b>test</b> set that played no part in it. When that is impossible, say how many prompts, models or
settings were tried, so that readers can discount the best score accordingly. Public leaderboards where many teams
submit against one fixed test set face the same effect.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Keep a test set that nothing was chosen on.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Best of k.",
             "code": """best = max(prompts, key=lambda p: score(p, test))      # chosen on the test ...
print(score(best, test), score(best, fresh))           # ... only fresh questions tell the truth""",
             "answer": "overfit.py scores all 40 prompts on both sets and simulates choosing the best of k.",
             "why": "Choose on half of the test and measure on the other half: how much of the gap disappears?"},
        ],
    },
]
