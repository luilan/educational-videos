"""Study guide content for Evaluating LLMs, Hands-On, episode 14: Can We Trust the Leaderboard? (series finale).

Build:  python framework/study_guide.py evals e14
Every number comes from code/e14_leaderboard (leaderboard.py, reworded.py, analyze.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 14",
    "title": "Can We Trust the Leaderboard?",
    "tagline": "Five systems, one number each, and every check from this series",
    "duration": "2:14",
    "intro": """<p>A leaderboard of five systems on our 200 test questions reads: step by step 97%, a model fine-tuned on the
test 85%, a prompt chosen on the test 63.5%, the chat model 62%, the base model 55.5%. Checked with intervals, other
wordings, fresh questions and reworded questions, almost every ranking dissolves: the tuned prompt's lead is noise, the
contaminated model survives fresh questions from the same templates but drops to last on reworded ones, and the base
model rises to second. One result survives every check: thinking step by step is better.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> the whole series, especially episodes 2, 3, 6 and 8. Code:
<code>code/e14_leaderboard</code> (Python with PyTorch and transformers; a few hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A leaderboard and its first checks",
        "segment": (7.7, 58.7),
        "figures": [{"t": 15.8, "caption": "A leaderboard: five systems, one number each."},
                    {"t": 35.9, "caption": "Step by step 97%, fine-tuned on the test 85%, prompt chosen on the test 63.5%, "
                                           "chat model 62%, base model 55.5%."},
                    {"t": 49.9, "caption": "With intervals: prompt chosen on the test vs chat model +1.5 (−3 to +6): no "
                                           "difference; chat vs base +6.5 (+1.5 to +11.5)."},
                    {"t": 58.5, "caption": "Other labels: the chat model falls to 53.5–57.5%; with Q:/A: the base model is ahead."}],
        "body": [
            """<p>Five systems answer the 200 test questions: Qwen's chat model with three solved examples (A), its base model
(B), the chat model thinking step by step (C), the chat model with the prompt chosen on this test in episode 8 (E), and
the chat model fine-tuned on these very test questions (F). The leaderboard reads C, F, E, A, B.</p>""",
            "{fig0}",
            "{fig1}",
            """<p><b>Intervals</b> (episode 2): E beats A by 1.5 points with a paired interval from −3 to +6, so there is no
evidence of a difference. A beats B by 6.5 points (+1.5 to +11.5), which holds on this test.</p>""",
            "{fig2}",
            """<p><b>Wording</b> (episode 3): with other question and answer labels, A drops from 62% to between 53.5% and
57.5%, and with “Q: / A:” B scores 58% against A's 53.5%. The order of A and B depends on the format.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>A ranking is only as strong as its smallest gap relative to its
uncertainty and its sensitivity to wording.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is E's lead over A on the test not evidence that E's prompt is better?",
             "answer": "The difference (+1.5) is far inside its interval (−3 to +6), and E's prompt was chosen on these same "
                       "questions, which inflates its score.",
             "why": "Episodes 2 and 8."},
        ],
    },
    {
        "title": "Fresh and reworded questions",
        "segment": (59.2, 99.7),
        "figures": [{"t": 71.8, "caption": "Fresh questions, same templates: E slips below A; F still 82%."},
                    {"t": 87.5, "caption": "Reworded questions: F falls to last (57.5%), B rises to second (68.5%), C 100%."},
                    {"t": 99.5, "caption": "Ranks on test, fresh and reworded questions: only step by step stays first."}],
        "body": [
            """<p>On <b>fresh questions</b> from the same templates (episode 8's check), E falls below A (59% against
61.5%), as a choice made on the test should. But F, trained on the test, still scores 82%. Fine-tuning on 200 questions
from five templates taught it the templates themselves, so new questions written the same way cannot expose it.</p>""",
            "{fig0}",
            """<p><b>Reworded questions</b> keep the arithmetic and change the words: “A jar holds 62 marbles. Farid puts 46
more marbles into it…”. Here F falls to last place (57.5%), B rises to second (68.5%, now 8 points ahead of A, interval
+3.5 to +13), and C solves all 200. Contamination need not be the exact questions: training on the benchmark's style
inflates scores that only a change of style reveals.</p>""",
            "{fig1}",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Test outside the benchmark's own distribution: new questions in
the same words check memorisation of items, new words check memorisation of the format.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many points does F lose from the test to the reworded questions (85% → 57.5%)?",
             "answer": "27.5.", "why": "85 − 57.5 = 27.5.",
             "key": {"parts": [{"label": None, "value": 27.5, "tol": 0.05, "unit": None}]}},
        ],
    },
    {
        "title": "What survives",
        "segment": (100.2, 131.8),
        "figures": [{"t": 113.3, "caption": "The series in one table: one lesson per episode."},
                    {"t": 122.6, "caption": "Trust differences that survive intervals, rewording, fresh questions and an "
                                            "untouched test."}],
        "body": [
            """<p>Of everything the leaderboard claimed, one result survives every check: thinking step by step is better.
Every other position depends on the questions, the wording, or what the system was tuned or trained on. That is the
series in one experiment: the setup is part of the score (1), scores need intervals (2), wording moves them (3),
scorers and judges must be checked (4, 10, 11), test data must stay unseen (6), and choices must be made off the test
(8).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>A leaderboard number is a claim; trust the differences that survive
the checks that could break them.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Which single check exposed system F, and why did fresh questions not?",
             "answer": "Reworded questions; fresh questions used the same templates that F had been trained on.",
             "why": "Contamination can be of format, not only of items."},
        ],
    },
]
