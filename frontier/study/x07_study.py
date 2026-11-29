"""Study guide content for The Frontier: Self-Improvement and Memory, episode 7: Does It Understand Its Edits?

Build:  python framework/study_guide.py frontier x07
Every number comes from code/x07_does_it_understand_its_edits (ablate.py, 2026-11-29) and episodes 4–5.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 7",
    "title": "Does It Understand Its Edits?",
    "tagline": "Working is not the same as knowing why",
    "duration": "1:56",
    "intro": """<p>In episode 5 our small model made six edits to its own weights and became clearly better on fresh
problems. This episode asks the sceptical question: did it understand what it did? Three tests answer it. We ask the
model to predict each edit's effect, measure each edit alone, and remove each edit in turn. Then we put the whole
self-editing arc together and list what it takes to tell real self-improvement from luck.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3–5 of this series (random baseline,
self-editing, diagnosis and probe). Code: <code>code/x07_does_it_understand_its_edits</code> (Python with PyTorch and
transformers ≥ 5.2; about 2.5 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Test 1: ask it",
        "segment": (7.7, 34.2),
        "figures": [{"t": 20.0, "caption": "Episode 5: six self-edits took Qwen3.5-0.8B from 34.8% to 42.4% on 1,000 "
                                           "fresh problems."},
                    {"t": 34.0, "caption": "Asked before any measurement whether each edit makes it better or worse at "
                                           "addition, the model said “worse” six times out of six."}],
        "body": [
            """<p>Episode 5's model kept six edits, each scaling one of its normalization vectors, and went from 34.8%
to 42.4% on 1,000 fresh problems. If it understood its edits, it should be able to say what they do.</p>""",
            "{fig0}",
            """<p>Before measuring anything, we showed the original model each edit and asked whether it would make it
better or worse at adding three 3-digit numbers, and why. It answered <b>“worse” for all six</b>, each time with
the same textbook reason: normalization layers “are designed to normalize the input distribution”, so scaling them
“will distort” it. A general rule recited, not a prediction about these edits.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The model could not predict the effect of edits that it had
itself proposed and kept.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a model can explain an edit convincingly, the edit must work for that reason.”",
             "answer": "False.", "why": "Explanations are text; here the model's explanations even predicted the wrong "
                                        "direction for every edit.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Tests 2 and 3: ablations",
        "segment": (34.8, 62.5),
        "figures": [{"t": 47.7, "caption": "Each edit alone on the original model: +0.2 to +1.3 points; sum 4.3. All six "
                                           "together: +7.6."},
                    {"t": 62.3, "caption": "Removing one edit from the final model: two cost nothing (passengers); "
                                           "layer 1 × 0.3 costs 3.8 points."}],
        "body": [
            """<p>An <b>ablation</b> measures what a part is worth by taking it away (or adding it alone). <b>Alone</b>,
applied to the original model, each edit helps a little: +0.2, +0.4, +0.4, +1.0, +1.3 and +1.0 points, 4.3 in
total. <b>Together</b> they give +7.6. The edits interact: each makes the others more useful.</p>""",
            "{fig0}",
            """<p><b>Leave one out</b>: removing one edit from the final model. Two of the six, layer 1 × 0.9 (round 2)
and layer 3's input norm × 1.1 (round 18), can be removed at no cost (42.4% and 42.5% without them): they are
<b>passengers</b>, kept by the loop but doing nothing. The most important, layer 1 × 0.3, costs 3.8 points when
removed; layer 6 × 1.5 costs 2.3; each layer 2 × 0.5 costs 1.7.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Ablations show which edits matter: here two were passengers
and the gain came from a few edits working together.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The six edits alone add 4.3 points in total, together 7.6. How many points come from "
                                    "their interaction?",
             "answer": "3.3.", "why": "7.6 − 4.3.",
             "key": {"parts": [{"label": None, "value": 3.3, "tol": 0.05, "unit": None}]}},
            {"kind": "mc", "q": "Removing an edit from the final model leaves the score unchanged. What does that show?",
             "options": ["The edit is harmful", "The edit contributes nothing in the final model (a passenger)",
                         "The edit is the most important", "The test is broken"],
             "answer": "B.", "why": "Its presence changes nothing measurable on fresh problems.",
             "key": {"choice": 1}},
        ],
    },
    {
        "title": "What the practice set saw",
        "segment": (63.0, 87.3),
        "figures": [{"t": 73.5, "caption": "Every edit was kept for exactly one more practice problem (+2.1 points); on "
                                           "fresh problems their worth ranges from nothing to 3.8 points."},
                    {"t": 87.1, "caption": "The arc: blind self-edits fooled the practice set, random edits did as well, "
                                           "and with a diagnosis the gains were real but not understood."}],
        "body": [
            """<p>Each of the six edits was accepted because it got exactly one more of the 48 practice problems right:
+2.1 points every time. On fresh problems their worth ranges from nothing (the passengers) to 3.8 points. The test
that chose the edits could not tell a passenger from the most important edit; a 48-problem practice set is too
coarse.</p>""",
            "{fig0}",
            """<p>The whole arc so far: in episode 4, blind self-edits raised the practice score (23% → 35%) but not the
held-out score. Random edits in the same loop (episodes 3 and 4) did as well. In episode 5, with a diagnosis and a
self-probe, the gains were real on fresh problems; but the model ignored its own probe, could not predict its edits'
effects, and kept passengers.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A small practice set can accept edits but cannot rank them;
real effects only show on many fresh problems.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many points is one practice problem worth with 48 problems (1 decimal)?",
             "answer": "2.1.", "why": "100 / 48.",
             "key": {"parts": [{"label": None, "value": 2.1, "tol": 0.05, "unit": None}]}},
        ],
    },
    {
        "title": "Telling real improvement from luck",
        "segment": (87.8, 107.5),
        "figures": [{"t": 101.6, "caption": "Fresh problems never used to choose, a random baseline in the same loop, and "
                                            "ablations edit by edit; a model's own explanation is not evidence."},
                    {"t": 107.3, "caption": "In code: an ablation undoes one edit, scores the model on fresh problems, "
                                            "and puts the edit back."}],
        "body": [
            """<p>Four rules come out of this arc for judging any claim that a model improved itself:</p>
<ul><li><b>Fresh problems</b> that were never used to choose anything.</li>
<li><b>A random baseline</b> with the same loop and budget.</li>
<li><b>Ablations</b>, edit by edit, to see what actually matters.</li>
<li>Do not count the model's own <b>explanation</b> as evidence: here it was wrong six times out of six.</li></ul>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Self-improvement must be shown by measurement against
baselines, never by the model's account of itself.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Leave-one-out ablation.",
             "code": """for edit in kept_edits:
    undo = remove(model, edit)
    print(edit, score(model, fresh_problems))   # what this edit is worth
    undo()                                       # put it back""",
             "answer": "ablate.py runs the ask, alone and leave-out tests; try removing pairs of edits.",
             "why": "Removing parts one at a time shows what each contributes."},
        ],
    },
]
