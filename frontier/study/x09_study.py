"""Study guide content for The Frontier: Self-Improvement and Memory, episode 9: Can It Keep Going?

Build:  python framework/study_guide.py frontier x09
Every number comes from code/x09_can_it_keep_going (harness.py, base_test.py, 2026-12-01) and episodes 4–8.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 9",
    "title": "Can It Keep Going?",
    "tagline": "Where self-improvement loops stop, and what they cost",
    "duration": "2:20",
    "intro": """<p>Recursive self-improvement imagines a loop that keeps getting better. This episode runs episode 8's
harness-rewriting loop for longer, on a harder task, and records the cost of every round. The loop made one quick
jump, then stalled for fourteen rounds, then made a second jump that cost about a hundred times more per answer. It
ends the first arc with three ways such loops stop, why a held-out test and a person's sign-off are needed, and a
summary of what self-improvement achieved in arc 1.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3–8 of this series, above all episode 8 (the
harness loop). Code: <code>code/x09_can_it_keep_going</code> (Python with PyTorch and transformers ≥ 5.2; about 15
hours on a CPU for 20 rounds).</div>""",
}

CONCEPTS = [
    {
        "title": "A longer run on a harder task",
        "segment": (7.7, 42.6),
        "figures": [{"t": 28.5, "caption": "Multiplying a 3-digit by a 2-digit number: the bare harness gets 10% of "
                                           "practice and 18% of held-out problems."},
                    {"t": 42.4, "caption": "Round 1 (5 minutes): practice 65%, held-out 66%, with instructions that copy "
                                           "its own task description."}],
        "body": [
            """<p>The task: multiply a 3-digit number by a 2-digit one (“What is 237 * 83?”). Qwen3.5-0.8B with the bare
harness (no instructions, just the number, 12 tokens) gets 10% of 48 practice problems and 18% of 100 held-out ones.
With “Think step by step.” and a 400-token scratchpad it would get 48% (our base test), so there is room to
improve. The loop is episode 8's, planned for 25 rounds of 3 proposals.</p>""",
            "{fig0}",
            """<p>Round 1 took 5 minutes. Practice rose to 65% and held-out to 66% (15 tokens per answer). The kept
instructions are the model's own task description copied back: “Rewrite your harness parameters to improve your
multiplication solving performance…”. Text that is meaningless as an instruction to a solver helped anyway, so the
loop kept it.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The loop keeps whatever scores, including text that makes no
sense as an instruction.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The round-1 instructions were kept because the model understood why they help.”",
             "answer": "False.", "why": "They were kept only because the practice score went up.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "A long plateau, then a costly jump",
        "segment": (43.1, 79.7),
        "figures": [{"t": 54.4, "caption": "Rounds 2–15: nothing kept, 6.8 hours and 230,905 tokens; its scratchpads had "
                                           "8–300 tokens and mostly scored near 0%."},
                    {"t": 69.5, "caption": "Round 16 (4 hours): scratchpad, 400 tokens, 5 votes: practice 90%, held-out "
                                           "88%, at 1,443 tokens per answer instead of 16."},
                    {"t": 79.5, "caption": "Rounds 17–20: nothing; round 21 was stopped after 4 hours. 20 rounds: 15.2 "
                                           "hours, 519,843 tokens."}],
        "body": [
            """<p>Then fourteen rounds of nothing: 6.8 hours and 230,905 generated tokens. The model kept proposing
scratchpads with budgets far too small for multi-digit working (8 to 300 tokens); they scored 0–29%.</p>""",
            "{fig0}",
            """<p>Round 16 alone took 4.1 hours: a 400-token scratchpad with 5 votes (“You are a multiplication
solver…”). Practice 90%, held-out <b>88%</b>. But each answer now costs 1,443 generated tokens, about 96 times round
1's 15.</p>""",
            "{fig1}",
            """<p>Rounds 17 to 20 kept nothing. Round 21 was still running after more than four hours, testing expensive
proposals, and we stopped it. In all: 20 rounds, 15.2 hours, 519,843 tokens.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Progress came in two jumps separated by a long plateau, and
the second jump cost about a hundred times more per answer.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Round 1's harness used 15 tokens per answer and round 16's 1,443. About how many "
                                    "times more is that (nearest whole number)?",
             "answer": "96.", "why": "1,443 / 15 ≈ 96.",
             "key": {"parts": [{"label": None, "value": 96, "tol": 1, "unit": None}]}},
        ],
    },
    {
        "title": "Three walls, and a person's sign-off",
        "segment": (80.2, 109.2),
        "figures": [{"t": 95.2, "caption": "Three walls: the test runs out, the search runs out, and each gain costs more "
                                           "because the score ignores cost."},
                    {"t": 109.0, "caption": "A held-out test catches gains that don't transfer; a person catches what the "
                                            "score can't see."}],
        "body": [
            """<p>Self-improvement loops stop at three kinds of wall:</p>
<ol><li><b>The test runs out.</b> In episode 8 every practice problem was right by round 16; with nothing left to
climb, the loop has no signal.</li>
<li><b>The search runs out.</b> Here, 14 rounds passed without a kept change: the editor kept proposing variations
that could not work.</li>
<li><b>Each gain costs more.</b> The score counted only accuracy, so the loop happily traded a hundred times the
compute for 22 more points.</li></ol>""",
            "{fig0}",
            """<p>A <b>held-out test</b> catches gains that do not transfer to new problems. A <b>person</b> catches what the
score cannot see: a copied prompt kept as instructions, a nonsense rounding rule (episode 8), a hundredfold increase
in compute. Neither replaces the other.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A self-improvement loop optimizes only its score; held-out
tests and human sign-off cover what the score leaves out.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "How could the loop's score be changed so that it would not trade unlimited compute for "
                                   "accuracy?",
             "answer": "Include cost in the score, for example accuracy minus a penalty per generated token, or a hard "
                       "budget on tokens per answer.",
             "why": "Whatever the score ignores, the loop will spend freely."},
        ],
    },
    {
        "title": "Arc 1 in one table",
        "segment": (109.7, 131.8),
        "figures": [{"t": 124.4, "caption": "Weights: small and fragile. With a diagnosis: real, not understood. Harness: "
                                            "large, mostly one known trick. Every claim needed a held-out test and a "
                                            "random baseline."},
                    {"t": 131.6, "caption": "In code: a round limit, a budget, and a held-out check plus a person's "
                                            "sign-off before anything ships."}],
        "body": [
            """<p>The first arc in one table:</p>
<ul><li><b>Edits to weights</b> (episodes 4 and 7): small, fragile gains, matched by random edits.</li>
<li><b>With a diagnosis and a self-probe</b> (episode 5): real gains on fresh problems, but the model could not
predict its own edits.</li>
<li><b>Edits to the harness</b> (episodes 8 and 9): large gains, mostly from one known trick (room to write the
working), at a growing compute cost.</li></ul>
<p>Every claim needed a held-out test and a random baseline. The second arc turns to memory, starting with an agent
that forgets everything between tasks.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Self-improvement worked best where it unlocked what the model
could already do, and always needed outside checks.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A loop with a stop rule.",
             "code": """for round in range(MAX_ROUNDS):                     # a round limit
    if tokens_used > BUDGET:                         # a budget
        break
    harness = improve(harness)                       # keep if practice improves
ship = held_out(harness) and person_signs_off(harness)""",
             "answer": "harness.py logs seconds and tokens per round; add a token penalty to the score and rerun.",
             "why": "Limits and sign-off are part of the loop, not an afterthought."},
        ],
    },
]
