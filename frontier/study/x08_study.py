"""Study guide content for The Frontier: Self-Improvement and Memory, episode 8: Rewriting Its Own Harness.

Build:  python framework/study_guide.py frontier x08
Every number comes from code/x08_rewriting_its_own_harness (harness.py, 2026-11-29/30) and arXiv 2505.22954.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 8",
    "title": "Rewriting Its Own Harness",
    "tagline": "Keep the weights. Change everything around them",
    "duration": "2:36",
    "intro": """<p>Episodes 4–7 tried self-improvement through the weights and found small, fragile gains. The other
lever is the <b>harness</b>: everything around the model that decides how a question is put to it and how its answer
is read. We let our small model rewrite its own harness with the same keep-if-better loop. Accuracy on held-out
problems went from 26% to 95%, without touching a single weight. Then a random baseline matched it, which tells us
where the gain really came from.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3–4 of this series (random baselines, the
self-edit loop); the Agents series, episode 1 (what a harness is). Code: <code>code/x08_rewriting_its_own_harness</code>
(Python with PyTorch and transformers ≥ 5.2; about 8 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The other lever: the harness",
        "segment": (7.7, 56.9),
        "figures": [{"t": 27.1, "caption": "The Darwin Gödel Machine (arXiv 2505.22954, May 2025): a coding agent "
                                           "modifies its own code; SWE-bench 20% → 50%."},
                    {"t": 44.6, "caption": "Our harness has four settings; it starts bare (no instructions, just the "
                                           "number, 12 tokens): 23% practice, 26% held-out."},
                    {"t": 56.7, "caption": "The same loop as for weights: read harness, score and wrong answers; write a "
                                           "new harness; keep it if the practice score rises."}],
        "body": [
            """<p>A model's behaviour depends on its weights and on its <b>harness</b>: the instructions it is given,
the tools and output format, how its answer is parsed, whether it is sampled several times. The Darwin Gödel Machine
(Zhang, Hu, Lu, Lange and Clune, arXiv 2505.22954, May 2025) let a coding agent iteratively modify its own code,
improving SWE-bench from 20.0% to 50.0%.</p>""",
            "{fig0}",
            """<p>Our harness for Qwen3.5-0.8B on the addition task has four settings: <b>instructions</b> (text put
before every question), <b>scratchpad</b> (write the working and read the last number, or answer with just the
number), <b>max_tokens</b> (output budget) and <b>votes</b> (several samples, majority vote). It starts bare: no
instructions, just the number, 12 tokens: 22.9% practice, 25.5% held-out.</p>""",
            "{fig1}",
            """<p>The loop is the one used for weights. Each round the model reads its current harness, its practice
score and up to 12 of its wrong answers, and writes three new harnesses as JSON; the best is kept if it raises the
practice score. 20 rounds. The weights never change.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Self-improvement can act on the harness instead of the
weights: same loop, a different thing being edited.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Name two things that belong to a model's harness and not to its weights.",
             "answer": "For example: the instructions it is given, the output budget, whether it writes working, how the "
                       "answer is parsed, majority voting, the tools it can call.",
             "why": "Anything around the model that shapes the question or reads the answer."},
        ],
    },
    {
        "title": "What it changed",
        "segment": (57.4, 104.5),
        "figures": [{"t": 64.4, "caption": "Round 1: new instructions only: practice 23% → 50%, held-out 26% → 37%."},
                    {"t": 77.0, "caption": "Round 9: scratchpad on, 100 tokens, “Be precise with arithmetic… Do not show "
                                           "intermediate steps”: 94% practice, 89% held-out."},
                    {"t": 88.5, "caption": "Round 16: 100% practice, 95.5% held-out; cost from 6 to about 100 generated "
                                           "tokens per problem."},
                    {"t": 104.3, "caption": "Odd parts: a kept rule to round answers that are off by 10 or 20; "
                                            "10-token scratchpads at 0%; 8 invalid replies, one in Chinese."}],
        "body": [
            """<p>The model changed the <b>instructions</b> first. Round 1's new text (“Evaluate each question
carefully…”) with no other change took practice from 23% to 50% and held-out from 26% to 37%: just words.</p>""",
            "{fig0}",
            """<p>Then the <b>scratchpad</b>. In round 9 it turned on its working, with a 100-token budget, and told
itself “Be precise with arithmetic. Do not show intermediate steps.”: 93.8% practice and 89.0% held-out. By round 16
every practice problem was right and held-out reached <b>95.5%</b>.</p>""",
            "{fig1}",
            """<p>The price is compute: generated tokens per problem went from 6 to about 100 (round 15's version used
over 300). The model spends more tokens to write out its arithmetic, and that is what makes it right.</p>""",
            "{fig2}",
            """<p>Not all of it made sense. The final instructions contain “When an answer is not exactly equal but
the difference is small (within 10 or 20), round it”, meaningless for exact sums, but harmless, so the loop kept
it. Scratchpads with budgets of 10 or 32 tokens scored 0% (the working was cut off before the answer); 8 of its 60
replies were not valid harnesses, one of them written in Chinese.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>The model's harness edits raised held-out accuracy from 26%
to 95%, mostly by giving itself room to write its working.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Generated tokens per problem went from 6 to 101. How many times more is that "
                                    "(nearest whole number)?",
             "answer": "About 17.", "why": "101 / 6 ≈ 16.8.",
             "key": {"parts": [{"label": None, "value": 17, "tol": 0.5, "unit": None}]}},
            {"kind": "tf", "q": "“Every instruction the loop kept is useful.”",
             "answer": "False.", "why": "The rounding rule was kept because the harness as a whole scored higher; the "
                                        "loop never tested the rule on its own (episode 7's passengers).",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Against random search",
        "segment": (105.0, 125.7),
        "figures": [{"t": 125.5, "caption": "Random harnesses from a menu of plausible settings: “Think step by step”, "
                                            "scratchpad, 400 tokens in round 1 (93.5%), 96.0% by round 19; the model's "
                                            "95.5% uses about half the tokens."}],
        "body": [
            """<p>The random baseline draws harnesses from the same space, with instructions picked from a short menu
of plausible ones (“Think step by step.”, “You are a careful calculator.”, …) and votes fixed at 1 to keep it
affordable. In round 1 it drew “Think step by step.” with a scratchpad and 400 tokens: 93.5% held-out. By round 19
(“You are a careful calculator.”) it reached <b>96.0%</b>, as good as the model's 95.5%. The model needed nine rounds
to find the scratchpad, but its final harness uses about half the tokens (101 against 187 per problem).</p>
<p>Note the menu: its instructions were written by a person, so the random baseline starts from human knowledge of
what helps. That is fair for the question we asked, whether the model's reasoning beats chance over the same
options, but it is not chance over all possible text.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Random search over a sensible menu matched the model's own
harness rewrites; the gain came from the space, not from the model's insight.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Why did random search find a good harness in round 1?",
             "options": ["It was lucky only", "Half the random harnesses turn the scratchpad on with a large budget, the "
                         "one change that matters most", "It used more votes", "It saw the held-out problems"],
             "answer": "B.", "why": "When one simple setting carries most of the gain, chance finds it quickly.",
             "key": {"choice": 1}},
        ],
    },
    {
        "title": "Harness versus weights",
        "segment": (126.2, 149.1),
        "figures": [{"t": 141.7, "caption": "The model could already add; the harness gave it room to work. Harness "
                                            "changes are cheap to try, easy to read and easy to undo."},
                    {"t": 148.9, "caption": "In code: the harness is a small dictionary; the model writes a new one and it "
                                            "is kept if it scores higher. The weights never change."}],
        "body": [
            """<p>The model could already add three-digit numbers; it just failed when forced to answer in 12 tokens.
The harness gave it room to work. Most of the gain is one well-known trick (let the model write its working), and a
random pick from a human-written menu finds it. Compared with weight edits, harness changes are cheap to try, easy to
read (you can see exactly what changed) and easy to undo. The next episode asks how far such loops can go, and what
stops them.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Before editing weights, try the harness: here it unlocked an
ability the model already had.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Harness rewriting.",
             "code": """harness = START          # no instructions, just the number, 12 tokens
new = parse(model.generate(describe(harness, score, wrong_answers)))
if run(new, practice) > run(harness, practice):
    harness = new                     # the weights never change""",
             "answer": "harness.py runs the model's rewrites (self) and the random baseline (random); try removing the "
                       "rounding rule from the final harness.",
             "why": "The loop is the one used for weights; only the edited object differs."},
        ],
    },
]
