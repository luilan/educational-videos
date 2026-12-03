"""Study guide content for Interpretability, Hands-On, episode 14: Do We Understand It? (series finale).

Build:  python framework/study_guide.py interpretability i14
Every number comes from code/i14_do_we_understand_it (understand.py, midlayer.py; 2026-12-03) and, for compression,
code/i11_circuit_for_addition.
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 14",
    "title": "Do We Understand It?",
    "tagline": "Predict, control, compress: scoring our explanation of the adder",
    "duration": "1:59",
    "intro": """<p>The finale scores our explanation of the adder three ways. <b>Predict</b>: the digits, the carry and
the answer digits explain 95–98% of its activations on new sums. <b>Control</b>: copying the whole activation where
our probes found the carry changes almost nothing, because layer 2 recomputes the carry from the digits; pushing by the
average carry difference after layer 2's attention moves the tens digit of all 293 test answers by exactly one (a
random push of the same size: 9%). <b>Compress</b>: all heads but 218 of 512 neurons are needed. The failed test was
the most informative one.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1, 2, 11 and 13. Code:
<code>code/i14_do_we_understand_it</code> (Python with PyTorch; about 2 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Predict",
        "segment": (7.7, 32.5),
        "figures": [{"t": 17.9, "caption": "Three tests of an explanation: predict, control, compress."},
                    {"t": 32.3, "caption": "Variance of the activation at “=” explained by our variables on new sums: 98% "
                                           "after layer 1, 95% after layer 2."}],
        "body": [
            """<p>What would it mean to understand a model? Three tests, each stronger than looking: an explanation should
<b>predict</b> what the model computes, let us <b>control</b> what it does, and <b>compress</b> it into a smaller
description. We score our explanation of the adder, built over episodes 1–13.</p>""",
            "{fig0}",
            """<p>The story says the adder computes the four input digits, the carry and the answer digits. A linear
regression from those variables (one-hot digits, the carry bit) to the residual stream at “=”, fitted on the training
sums, explains on new sums 92% of the variance after layer 1 with the input digits alone, 92% with the carry and 98%
with the answer digits; after layer 2, 75%, 76% and 95%. What remains is what our story does not capture linearly.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>An explanation predicts when its variables account for the
activations on inputs it was not built on.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does adding the carry barely raise R² after layer 1 (92.0% → 92.4%), although probes "
                                   "read the carry there at 99%?",
             "answer": "R² measures variance; the carry direction carries little of the activation's total variance, even "
                       "if it is perfectly readable.",
             "why": "Readable and large are different things; a small direction can be decoded perfectly."},
        ],
    },
    {
        "title": "Control",
        "segment": (33.0, 61.8),
        "figures": [{"t": 43.8, "caption": "First try: copy the whole activation after layer 1 at “=” from a sum with the "
                                           "opposite carry: 0.3% of answers change, 96% stay the same."},
                    {"t": 61.6, "caption": "After layer 2's attention: push by the average carry difference; ×1 moves all "
                                           "293 tens digits by one (random push: 9%)."}],
        "body": [
            """<p>If the carry is a variable inside the adder, we should be able to set it. An <b>interchange
intervention</b> (Geiger et al., 2021) copies the variable from a run where it has another value. Our probes read the
carry at “=” after layer 1 with 99% accuracy, so we copied from a second sum with the same tens digits and the opposite
carry (23+45 from 28+45). Copying even the whole 64-number activation there changes the answer in 0.3% of the 293 test
sums.</p>""",
            "{fig0}",
            """<p>The failure points to the reason: the first answer digit is written by layer 2, whose heads read the digit
positions again (episode 11) and recompute the carry. After layer 2's attention, at “=”, we add the average difference
between carry and no-carry activations (subtract it for sums with a carry). Every one of the 293 tens digits moves by
exactly one (23+45: 68 → 78). A random push of the same length moves 9%; half or one and a half times the push moves
about half; twice the push breaks the digit. The same push after layer 1 does nothing.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Where a variable can be read and where it is used can differ.
Control finds where it is used.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many of the 293 test sums did a random push of the same size move as predicted "
                                    "(8.5%; nearest whole number)?",
             "answer": "25.", "why": "0.085 × 293 ≈ 25.",
             "key": {"parts": [{"label": None, "value": 25, "tol": 0.6, "unit": None}]}},
        ],
    },
    {
        "title": "Compress, and the scoreboard",
        "segment": (62.3, 116.8),
        "figures": [{"t": 72.9, "caption": "Compress (episode 11): 8 of 8 heads and 218 of 512 neurons keep 97% of new sums."},
                    {"t": 85.1, "caption": "Scoreboard: predict yes; control yes, at the right place; compress partly."},
                    {"t": 96.3, "caption": "Every method of the series came with a test that could prove it wrong."},
                    {"t": 109.1, "caption": "Pushing the carry, where the model reads it."}],
        "body": [
            """<p>Compression asks how small a description reproduces the behaviour. Episode 11's learned gates kept all 8
heads and 218 of 512 neurons for 97% of new sums (random sets of 218 neurons: 2%). The heads compress into a clean
story, one job each; the neurons do not.</p>""",
            "{fig0}",
            """<p>The scoreboard: prediction, yes; control, yes, once we found where the carry is used; compression,
partly. Our own explanation failed a test first, and that failure told us more than the successes: the carry that
probes read after layer 1 is not the one the model uses.</p>""",
            "{fig1}",
            """<p>That has been the running question of the series: how do we know an explanation is true? Every method
came with a test that could prove it wrong: a control task for probes (episode 2), the tuned lens for the logit lens
(3), random vectors for steering (9), a 1-layer model for induction heads (10), random circuits and new sums for
circuits (11), the neighbours for fact edits (12), deletion, joint removal and other data for the illusions (13).</p>""",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>Understanding is an explanation that predicts, controls and
compresses, and survives the checks that could break it.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Push the carry.",
             "code": """d = mid[carry].mean(0) - mid[~carry].mean(0)   # after layer 2's attention, at "="
x[:, eq] += d                                    # no carry -> carry
x[:, eq] -= d                                    # carry -> no carry""",
             "answer": "midlayer.py runs this for 4 strengths, after layer 2's attention and after layer 1, with random "
                       "pushes as the control.",
             "why": "Try it for another variable: the units digit of the answer, at the next position."},
        ],
    },
]
