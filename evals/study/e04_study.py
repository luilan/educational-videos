"""Study guide content for Evaluating LLMs, Hands-On, episode 4: Scoring the Answer.

Build:  python framework/study_guide.py evals e04
Every number comes from code/e04_scoring (base_outputs.py, scoring.py, reading.json; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 4",
    "title": "Scoring the Answer",
    "tagline": "The model has answered. Who decides if it's right?",
    "duration": "1:51",
    "intro": """<p>800 answers, six scorers. On short answers they nearly agree, though exact match misses answers
written as sentences. On step-by-step answers exact match finds nothing while the last number and a Claude grader agree
on 97%. On a base model that keeps writing after its answer, the last number gives 26%, the “answer is” pattern
85.5% and the grader 92.5%. We read all 14 disagreements: the grader was right every time. And grading twice changed 3
of 800 verdicts, exactly the ambiguous ones.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the readers of an answer). Code:
<code>code/e04_scoring</code> (Python; Claude calls cost about $0.04).</div>""",
}

CONCEPTS = [
    {
        "title": "Six ways to read an answer",
        "segment": (7.7, 51.5),
        "figures": [{"t": 14.0, "caption": "Is this answer right? It depends on who reads it: 6 scorers, 800 answers."},
                    {"t": 29.5, "caption": "Exact, cleaned, first number, last number, “answer is”, and Claude as the grader."},
                    {"t": 42.8, "caption": "Short answers: exact 30%, last number 35%; exact misses answers written as "
                                           "sentences."},
                    {"t": 51.3, "caption": "Step-by-step answers: exact and first number 0%, last number and grader 97%."}],
        "body": [
            """<p>After the model answers, a <b>scorer</b> decides whether the answer is right. Simple scorers compare
strings: <b>exact match</b>, or exact match after cleaning spaces and commas. Others extract a number with a pattern:
the <b>first</b> or <b>last number</b>, or the number after “the answer is”, a pattern common in evaluation harnesses.
A <b>model grader</b> asks another model: here Claude sees the question, the reference answer and the response, and
says what final answer the response commits to and whether it is correct.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>On short answers the scorers nearly agree. Exact match gives 30% and the last number 35%: exact match
misses 10 right answers phrased as sentences (“Hiro has 92 marbles now.”).</p>""",
            "{fig2}",
            """<p>On step-by-step answers, exact match and the first number find nothing (the first number is usually one
from the question), while the last number and the grader agree on 97%.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>A scorer encodes an assumption about the answer's format; when
the format changes, the scorer can fail silently.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does the first number fail on step-by-step answers?",
             "answer": "The working starts by restating numbers from the question, so the first number is almost never "
                       "the result.",
             "why": "“Noor has 65 pencils…” — 65 comes first."},
        ],
    },
    {
        "title": "When the format gets messy",
        "segment": (52.0, 80.3),
        "figures": [{"t": 64.9, "caption": "The base model answers, then writes a new question: last number 26%, “answer "
                                           "is” 85.5%, grader 92.5%."},
                    {"t": 80.1, "caption": "All 14 disagreements read: the right number is in the working; the output was "
                                           "cut before or inside “The answer is”."}],
        "body": [
            """<p>The base model (no chat tuning) answers correctly and then keeps going: “The answer is 72.
[Question] A certain store sells computer accessories…”. Every number after the answer misleads the last-number regex
(26%). The “answer is” pattern finds the stated answer (85.5%), and the grader reads 92.5%.</p>""",
            "{fig0}",
            """<p>Who is right? We read all 14 answers where the pattern and the grader disagree. In every one the
correct number is stated in the working, and the output stops before “The answer is” (6), is cut off right after it by
the 64-token limit (5), or is cut in the middle of the number (3: “The answer is 9” for 92, which the pattern reads as
9). The grader agrees with a careful reading in all 14.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Read the disagreements between scorers: they show which
scorer fails, and why.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many of the base model's 200 answers does the grader accept (92.5%)?",
             "answer": "185.", "why": "0.925 × 200 = 185.",
             "key": {"parts": [{"label": None, "value": 185, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "Checking the grader",
        "segment": (80.8, 109.9),
        "figures": [{"t": 91.0, "caption": "A second grading run changed 3 of 800 verdicts, all answers cut off mid-number. "
                                           "Cost: $0.04."},
                    {"t": 99.9, "caption": "Match the scorer to the format, read disagreements, check the grader against "
                                           "itself."},
                    {"t": 102.7, "caption": "Two patterns and a grader."}],
        "body": [
            """<p>A model grader is itself a model, with its own noise. Grading all 800 answers a second time changed 3
verdicts, and all three were answers cut off in the middle of the number, where a reasonable reader could go either
way. Elsewhere the grader was consistent. Both runs together cost about four cents.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>No scorer is right everywhere. Choose one that fits the output
format, read where scorers disagree, and measure a grader's consistency before trusting it.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Two patterns and a grader.",
             "code": """last      = numbers(out)[-1] == answer
answer_is = re.search(r"answer is\\s*(-?\\d+)", out)
grader    = claude(f"Question: {q}\\nReference: {answer}\\nResponse: {out}\\nFinal answer? Correct?")""",
             "answer": "scoring.py runs all six scorers and the grader twice; reading.json records the hand reading.",
             "why": "Add a scorer that accepts \\boxed{N} or 'answer is N', whichever comes last."},
        ],
    },
]
