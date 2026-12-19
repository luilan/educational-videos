"""Study guide content for The Frontier, episode 20: Writing the Weights.

Build:  python framework/study_guide.py frontier x20
Paper numbers: arXiv 2611.18114 (13 Nov 2026) and the authors' run logs (code/x20_writing_the_weights/paper_runs.json).
Our numbers: code/x20_writing_the_weights (19 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 20",
    "title": "Writing the Weights",
    "tagline": "A transformer built by hand, no training",
    "duration": "2:40",
    "intro": """<p>In interpretable weight-space programming an AI agent writes a transformer's weights directly in code:
no training, one score per attempt. Claude Opus built 100%-accurate models for all 13 algorithmic tasks in the paper,
the median smallest with 166 parameters. I did the same for five-digit addition: one head reads the lower columns by
place value so the carry is a single threshold. Seven attempts took it from 12,720 to 1,348 parameters with no
mistakes on a million sums; float32 rounding was the main enemy; a fresh agent rebuilt it from 200 words; and
gradient descent could not fill the same small shape.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How LLMs Work (attention, MLPs, residual stream); the
Interpretability series helps. Code: <code>code/x20_writing_the_weights</code> (seconds per attempt; baselines 1 hour
each).</div>""",
}

CONCEPTS = [
    {
        "title": "Weight-space programming",
        "segment": (7.7, 55.2),
        "figures": [{"t": 30.5, "caption": "Write the weights, score on 200 examples, revise: the agent's loop. No "
                                           "training."},
                    {"t": 45.0, "caption": "13 tasks × 2 runs: Opus 26 of 26 at 100% on hidden tests; median smallest "
                                           "model 166 parameters (Sonnet 41,600, Haiku 100,000)."},
                    {"t": 54.5, "caption": "Readable brain models: position-in-scan features alone beat GPT-2 XL (0.104 "
                                           "vs 0.079), exposing a flaw in the data."}],
        "body": [
            """<p>The harness gives the agent one Python file with a small transformer and an empty
<code>write_weights()</code> function. The agent may change the architecture and set any weight in closed form, but may
not train (no gradients, no fitting) or compute answers outside the network. Each attempt is scored by exact-match
greedy generation on 200 examples; that single number is all it sees. Afterwards the best model is scored on 2,000 new
examples, the code is audited for hidden training, and the model must be rebuilt from a 200-word description.</p>""",
            '{fig0}',
            """<p>On 13 algorithmic tasks (addition, sorting, GCD, …) all 26 Claude Opus runs reached 100% on the hidden
set, and the median smallest 100% model had 166 parameters; the smaller agents' smallest models were far larger (41,600
for Sonnet, 100,000 for Haiku). The goal is readability: every weight was put there on purpose. The authors also wrote
brain encoding models this way; a readable story-listening model showed that features for the position within each scan
alone raised the correlation from 0.067 to 0.104, above GPT-2 XL (0.079): a confound at the edges of the scans.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Weights can be written, not only learned; a written model
explains itself because each part has a stated purpose.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times larger was the median smallest Sonnet model than Opus's (41,600 vs "
                                    "166)? (nearest whole number)",
             "answer": "About 251.", "why": "41,600 / 166 = 250.6.",
             "key": {"parts": [{"label": None, "value": 251, "tol": 1, "unit": None}]}},
            {"kind": "tf", "q": "“In weight-space programming the agent may run a few gradient steps to fine-tune its "
                                "hand-written weights.”",
             "answer": "False.", "why": "No training of any kind; runs are audited for it afterwards.", "key": {"value": False}},
        ],
    },
    {
        "title": "Addition by place value",
        "segment": (55.2, 91.8),
        "figures": [{"t": 78.5, "caption": "Head 0 reads the lower columns weighted by place value; head 1 the "
                                           "column's two digits; MLPs add the carry and wrap past 10."},
                    {"t": 91.0, "caption": "Attempt 1: 200/200, but 00000+99999 gave 199999: float32 rounding."}],
        "body": [
            """<p>The answer is written most significant digit first, so each digit needs the carry from all lower
columns. Head 0 attends from the answer position for column c to the input digits of columns i &lt; c with scores
ln(10^i), so softmax gives them weights proportional to 10^i. A sink token (value 0) takes the rest of a fixed total
Z, so the head's output times Z is exactly L = (A mod 10^c) + (B mod 10^c). The carry into column c is then one
threshold: L ≥ 10^c. Head 1 averages the two digits of column c. MLP 1 turns the threshold into 0 or 1 with two ReLUs
(a clipped ramp); MLP 2 subtracts 10 when the digit sum reached 10. The unembedding scores digit d as 2d·v − d², which
is largest at d = v.</p>""",
            '{fig0}',
            """<p>The first attempt scored 200/200 and 100% on 2,000 hidden examples, but a stress test of carry
boundaries found 26 failures, such as 00000+99999 → 199999. Each score had been computed as (s + 1000) − 1000, and in
32-bit floats the 1000s cost about four significant digits; at c = 5 the carry decision needs to tell 99,999 from
100,000.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Softmax can compute a weighted sum with any weights you can
write as exponentials; precision, not expressiveness, becomes the limit.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "For 12345 + 67890, what is L for the hundreds column (c = 2)?",
             "answer": "135.", "why": "45 + 90 = 135 ≥ 100, so there is a carry into the hundreds.",
             "key": {"parts": [{"label": None, "value": 135, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "With scores ln(10^i), what share of head 0's weight on columns 0 and 1 goes to "
                                    "column 1 (both numbers' digits, so 2 + 20)? (percent, one decimal)",
             "answer": "90.9%.", "why": "20 / 22 = 0.909.",
             "key": {"parts": [{"label": None, "value": 90.9, "tol": 0.05, "unit": "%"}]}},
        ],
    },
    {
        "title": "Compression, readability and training",
        "segment": (91.8, 142.8),
        "figures": [{"t": 102.5, "caption": "Seven attempts: 12,720 → 1,348 parameters at 100%; a million random sums "
                                            "without a mistake."},
                    {"t": 113.5, "caption": "Opus reached 27 parameters in float64; a 38-parameter float32 version "
                                            "scored 0.5%."},
                    {"t": 123.5, "caption": "A fresh agent rebuilt the model from 200 words: 100% at the first try."},
                    {"t": 142.0, "caption": "Backprop: the default 152k model reaches 100%; the 1,348-parameter shape "
                                            "stays near 0%."}],
        "body": [
            """<p>After the first success the protocol asks for simpler models. Mod 10 became a single step, the readout
a quadratic score, the residual stream shrank to its named dimensions, later stages reused a dimension, and the heads
got 7 query/key dimensions and a single value: 12,720 → 5,764 → 2,236 → 1,860 → 1,348 parameters, every one at 100%
(the last also on 1,000,000 random sums). A one-layer version failed at 96.5%, again on float32: its wrap step needed a
resolution of 10⁻⁵ over a range of 20. In the paper's logs Opus reached 27 parameters, but only in float64.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The readability test: a fresh agent, given only my 200-word description and a clean harness, rebuilt the
model and scored 100% at the first run (and no errors on a million sums), while listing eight details it had to guess.
Ordinary training is not worse at the task: the default 152,000-parameter transformer reached 100% in about ten
minutes. But trained from random weights in my 1,348-parameter shape, it stayed near 0% after an hour and 148 million
examples (one learning rate tried): the small solution exists, and gradient descent did not find it.</p>""",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>Hand-written models trade search for understanding: tiny,
readable and checkable, but they need a designer who already knows the algorithm.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "By what factor did the parameter count shrink from attempt 1 (12,720) to attempt 7 "
                                    "(1,348)? (one decimal)",
             "answer": "9.4.", "why": "12,720 / 1,348 = 9.44.",
             "key": {"parts": [{"label": None, "value": 9.4, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“Because gradient descent failed to train the 1,348-parameter shape, no 1,348-parameter "
                                "transformer can add five-digit numbers.”",
             "answer": "False.", "why": "The hand-written model is such a transformer; training failed to find it.",
             "key": {"value": False}},
        ],
    },
]
