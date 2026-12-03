"""Study guide content for Evaluating LLMs, Hands-On, episode 5: Multiple Choice Two Ways.

Build:  python framework/study_guide.py evals e05
Every number comes from code/e05_multiple_choice (make_mc.py, mc.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 5",
    "title": "Multiple Choice Two Ways",
    "tagline": "Read the letter, or weigh the options?",
    "duration": "1:59",
    "intro": """<p>Multiple choice can be scored by the letter the model picks or by how probable it finds each option's
text. On capital cities every method gives 97–99%, except length normalisation, which drops the base model to 83% by
favouring long names. On harder arithmetic questions the letter score of 39% turns out to be mostly a favourite letter
(D in 61% of answers; right in all four option orders on 1 question of 200), and scoring the option text gives 0.5%,
because the model prefers the number it just read in the question.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–3. Code: <code>code/e05_multiple_choice</code>
(Python with PyTorch and transformers; about 15 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Two ways to read a choice",
        "segment": (7.7, 55.4),
        "figures": [{"t": 13.6, "caption": "A multiple-choice question: four options, one right."},
                    {"t": 26.1, "caption": "With letters (written, or most probable), or without: the probability of each "
                                           "option's text."},
                    {"t": 40.0, "caption": "Capitals: 97–99% with every method, except per-token normalisation (base 83%)."},
                    {"t": 55.2, "caption": "Spain: Ulaanbaatar is unlikely in total (−15.78) but 5 tokens; per token (−3.16) "
                                           "it beats Madrid (−3.34)."}],
        "body": [
            """<p>Evaluation harnesses score multiple choice in two families of ways. With <b>letters</b>: list the
options as A–D and take the letter the model writes, or the letter it finds most probable as the next token. Without
letters, by <b>option probability</b> (often called cloze scoring): show only the question and compute the
log-probability of each option's text as the continuation; the most probable option wins. Because longer options
collect more negative log-probability, harnesses also offer <b>length normalisation</b>: divide by the number of tokens
(or characters).</p>""",
            "{fig0}",
            "{fig1}",
            """<p>On 107 capital-city questions, which the model knows, all methods agree at 97–99%, with one exception:
per-token normalisation drops the base model from 99.1% to 83.2%.</p>""",
            "{fig2}",
            """<p>The reason is in the tokens. “Ulaanbaatar” is 5 tokens; the first is very unlikely after “capital of
Spain”, but once it has started, the rest of the name is nearly certain. Its total log-probability (−15.78) is far
below Madrid's (−3.34), but per token (−3.16) it wins. Normalising by length removes a bias against long options and
introduces one in their favour.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>The way a choice is read is part of the benchmark; a correction
for one bias can add another.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why are the later tokens of “Ulaanbaatar” so probable?",
             "answer": "After the first piece of a rare name, the model knows how the name continues; those tokens have "
                       "probabilities near 1 (log-probability near 0), which pulls the average up.",
             "why": "Per-token averaging rewards options whose tokens are predictable from each other."},
        ],
    },
    {
        "title": "Favourite letters",
        "segment": (55.9, 87.3),
        "figures": [{"t": 74.0, "caption": "Arithmetic, base model: 38.9% by letter, but it picks D 60.9% of the time."},
                    {"t": 87.1, "caption": "By position of the right answer: A 3.5%, D 89.5%. Right in every order: 0.5%; in "
                                           "some order: 93.5%."}],
        "body": [
            """<p>On a hard set, the arithmetic problems with the answer and three near misses as options, the base model
scores 38.9% by letter, well above the 25% of guessing. But the letters it picks are far from uniform: D in 60.9% of
answers, B in 36.6%, A and C almost never.</p>""",
            "{fig0}",
            """<p>Showing every question in all four orders exposes this <b>position bias</b>. When the right answer is D
the model is right 89.5% of the time; when it is A, 3.5%. Only 1 of 200 questions is right in all four orders, while
93.5% are right in at least one. Most of the 38.9% is the favourite letter landing on the right answer.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Rotate the options through every position and report how
often the model is right in every order.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model that always answers D, on questions whose right answers are spread evenly over "
                                    "A–D: what accuracy (percent)?",
             "answer": "25%.", "why": "It is right exactly when the answer is D, one question in four.",
             "key": {"parts": [{"label": None, "value": 25, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "The model copies",
        "segment": (87.8, 117.1),
        "figures": [{"t": 98.9, "caption": "Option text on arithmetic: 0.5%; the most probable option is a number from the "
                                           "question in 199 of 200."},
                    {"t": 109.9, "caption": "The same questions: 38.9%, 0.5% in every order, 0.5% by option text."},
                    {"t": 113.2, "caption": "Every question in all four orders."}],
        "body": [
            """<p>Scoring the option text on the arithmetic set gives 0.5%, far below guessing. In 199 of 200 questions
the most probable option is the number already written in the question (for “Noor has 65 pencils… gets 7 more”, 65
has log-probability −3.87, the right 72 has −10.83). The model is not computing; it prefers numbers it has just read.
Option probability measures how natural a continuation is, which is not the same as how correct it is.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>The same model can look good, bad or terrible depending on how
its choice is read; compare every method with guessing.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> All four orders.",
             "code": """for shift in range(4):                                   # every option in every position
    opts = options[shift:] + options[:shift]
    right[shift] = ask(model, question, opts) == opts.index(answer)
consistent = all(right)                                  # right in every order""",
             "answer": "mc.py does this for both letter methods and reports accuracy by position.",
             "why": "Try a distractor that is not in the question: does option probability recover?"},
        ],
    },
]
