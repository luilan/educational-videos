"""Study guide content for Evaluating LLMs, Hands-On, episode 10: A Model as the Judge.

Build:  python framework/study_guide.py evals e10
Every number comes from code/e10_model_judge (answers.py, judge.py, review.json, rescore.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 10",
    "title": "A Model as the Judge",
    "tagline": "Can another model grade the answers? And can we trust it?",
    "duration": "1:48",
    "intro": """<p>Three judges graded 200 free-form answers: Qwen2.5-0.5B itself, Claude Haiku and Claude Sonnet. Qwen
said “correct” to every answer, right or wrong. The Claude judges agreed with our answer key on 97% and disagreed on the
same 6 answers, so we read them: in 5 the key was wrong, because a closing sentence mentioned another number. With the
corrected key both judges agree on all 200, and even without the reference their 1–10 ratings separate right from wrong
almost perfectly. All of it cost 72 cents.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (scoring the answer). Code:
<code>code/e10_model_judge</code> (Python; local Qwen plus Claude calls, about $0.72).</div>""",
}

CONCEPTS = [
    {
        "title": "Judges and how to test them",
        "segment": (7.7, 44.3),
        "figures": [{"t": 13.8, "caption": "Free-form answers are hard to score with a pattern: ask a model to judge."},
                    {"t": 32.7, "caption": "200 answers, key = last number (81.5% right); judges Qwen, Haiku, Sonnet; with and "
                                           "without the correct answer."},
                    {"t": 44.1, "caption": "Qwen as judge: says “correct” to 100% of right and 100% of wrong answers; ratings "
                                           "5.8 vs 6.0."}],
        "body": [
            """<p>When answers are long and free-form, a pattern cannot score them reliably, so evaluations increasingly use
a model as the <b>judge</b> (Zheng et al., 2023). The judge can be given the correct answer and asked whether the response
matches it, or given no reference and asked to rate the response. Either way, the judge is itself a measurement that
must be tested against answers whose correctness we know.</p>""",
            "{fig0}",
            """<p>We generated 200 step-by-step answers by Qwen2.5-0.5B to harder problems, at temperature 1.0 so that a good
share are wrong. Our answer key, the last number in each answer, says 81.5% are right. Three judges graded every answer
twice: with the correct answer (yes/no) and without it (a rating from 1 to 10).</p>""",
            "{fig1}",
            """<p>Qwen as its own judge says “correct” to every answer, right or wrong, and rates right and wrong answers the
same (5.8 and 6.0 on average). Its 81.5% “agreement” with the key is just the share of right answers. A judge too weak
to check the arithmetic cannot grade it.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A judge's agreement must be compared with what a judge that always
says yes would get.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is Qwen's 81.5% agreement with the key meaningless?",
             "answer": "It says yes to everything, so it agrees exactly on the 81.5% of answers that are right; any constant "
                       "“yes” judge would score the same.",
             "why": "Compare agreement with the base rate, or report false accepts and false rejects separately."},
        ],
    },
    {
        "title": "When the judge disagrees with the key",
        "segment": (44.8, 73.3),
        "figures": [{"t": 55.2, "caption": "Claude judges: 97% agreement with the key; without it, ratings rank right above "
                                           "wrong 94% of the time."},
                    {"t": 73.1, "caption": "The 6 disagreements: 5 errors in our key (“… after receiving the additional 8”), "
                                           "1 self-contradicting answer."}],
        "body": [
            """<p>Claude Haiku and Claude Sonnet agree with our key on 97% of the answers. Without the reference, their
ratings rank a right answer above a wrong one 94% of the time (the AUC).</p>""",
            "{fig0}",
            """<p>Both judges disagree with the key on the same six answers, which is a reason to read them. In five, the key
is wrong: the answer is right, but its closing sentence mentions another number (“Therefore, Jonas has 77 books in total
after receiving the additional 8 from Noor”), and the last-number rule reads 8. In the sixth, the answer writes the right
number in a box and then says “fifty-two”; the judges call it wrong, and so would a careful reader. We also read all 37
answers the key had marked wrong: no other errors.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>When an independent judge disagrees with your key, read the cases:
the key can be the one that is wrong.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many of the 200 answers are right under the corrected key (5 more right, 1 fewer)?",
             "answer": "167.", "why": "163 + 5 − 1 = 167 (83.5%).",
             "key": {"parts": [{"label": None, "value": 167, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "A validated judge",
        "segment": (73.8, 106.7),
        "figures": [{"t": 85.8, "caption": "Corrected key: both Claude judges 100% agreement; ratings AUC 99.7–99.8%; cost "
                                           "$0.72."},
                    {"t": 98.6, "caption": "A judge is only as good as its model; check it against known answers."},
                    {"t": 101.3, "caption": "The judge's instructions."}],
        "body": [
            """<p>Against the corrected key, both Claude judges agree on all 200 answers with the reference, and without it
their 1–10 ratings rank a right answer above a wrong one 99.7% (Haiku) and 99.8% (Sonnet) of the time; no wrong answer
gets 8 or more. On this task a strong judge is as good as a careful human reading, at a total cost of 72 cents.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Validate a judge on cases with known answers before trusting it on
cases without.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A judge prompt.",
             "code": '''judge("You are judging answers to arithmetic word problems. "
      "Rate the response from 1 (wrong or useless) to 10 (correct and clear). "
      "Check the arithmetic yourself.\\n\\nQuestion: ...\\nResponse: ...")''',
             "answer": "judge.py sends this (and the with-reference version) to each judge; rescore.py compares with both keys.",
             "why": "Try a harder task, where the judge cannot simply recompute the answer."},
        ],
    },
]
