"""Study guide content for Math for Machine Learning, Properly, episode 10: Landscapes and Minima.

Build:  python framework/study_guide.py math-ml m10 --video math-ml/media/videos/m10_scene/1080p60/LandscapeVideo.mp4
Every number comes from code/m10_landscapes/land.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 10",
    "title": "Landscapes and Minima",
    "tagline": "Walking straight lines through a network's loss",
    "duration": "1:59",
    "intro": """<p>A network's loss is a function of all its weights: a landscape in thousands or billions of
dimensions. We can't draw it, but we can evaluate it along straight lines between two weight vectors. Those lines show
that training goes almost straight downhill, that runs from different random starts end in separate valleys, and that
runs sharing a start stay in the same valley, which is why averaging weights works for them.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 7–9 (gradient descent, the Hessian). Code:
<code>code/m10_landscapes</code> (NumPy, PyTorch, SciPy; a few minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Saddles and separate minima",
        "segment": (8, 35),
        "figures": [{"t": 33.5, "caption": "x² − y²: flat at the centre but a saddle. (x² − 1)² : two minima with a hill "
                                           "between."}],
        "body": [
            """<p>A point where the gradient is zero can be a minimum, a maximum or a <b>saddle</b>; the Hessian tells
which. For f = x² − y² the Hessian at the origin has eigenvalues +2 and −2: uphill along x, downhill along y. A
minimum needs every eigenvalue ≥ 0. With many dimensions, it is very unlikely that all of thousands of curvatures are
positive at a random flat point, so most flat points that training meets are saddles, which gradient descent can
leave.</p>""",
            '{fig0}',
            """<p>A function can also have several separate minima. (x² − 1)² + y² has minima at (−1, 0) and (1, 0), and
going straight from one to the other passes over a hill of height 1 at the origin: a <b>barrier</b>.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Zero gradient isn't a minimum: check the signs of the
Hessian's eigenvalues.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "At a point with zero gradient, the Hessian has eigenvalues 3, 0.5 and −1. What is it?",
             "options": ["A minimum", "A maximum", "A saddle", "Impossible to say"],
             "answer": "C.", "why": "Mixed signs: up in some directions, down in one.", "key": {"choice": 2}},
            {"kind": "number", "q": "f = (x² − 1)². What is the height of the barrier between its two minima?",
             "answer": "1.", "why": "f(0) − f(±1) = 1 − 0.",
             "key": {"parts": [{"label": None, "value": 1, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Straight lines through a real landscape",
        "segment": (35, 71),
        "figures": [{"t": 55.0, "caption": "From the initial weights to the trained ones, the held-out loss falls "
                                           "smoothly: 4.24 → 2.15."},
                    {"t": 70.0, "caption": "Between two runs from different random starts the loss climbs to 3.18 "
                                           "halfway: a barrier of 1.04."}],
        "body": [
            """<p>For weight vectors w<sub>A</sub> and w<sub>B</sub>, evaluate the loss at (1 − α) w<sub>A</sub> +
α w<sub>B</sub> for α from 0 to 1. The <b>barrier</b> is the highest loss on the line minus the average of the two
ends. The model: a character-level network (previous 3 characters → next, 15,697 weights) trained with Adam for 1,500
steps on Tiny Shakespeare.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>From the initialisation to the trained weights, the held-out loss falls almost all the way, from 4.24 to
2.14 (it ends at 2.15: a tiny rise in the last tenth). No hills to climb. Between two runs started from different
random weights, both ending at 2.15, the loss halfway is 3.18: a barrier of 1.04, as large as most of the training
progress. The two solutions are in different valleys.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Equally good solutions can be separated by high barriers in
weight space.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Ends 2.148 and 2.146, highest point 3.184. What is the barrier? (two decimals)",
             "answer": "1.04.", "why": "3.184 − (2.148 + 2.146)/2 = 1.037.",
             "key": {"parts": [{"label": None, "value": 1.04, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "w_A = (1, 3), w_B = (5, −1). What is the first coordinate of the point at α = 0.25?",
             "answer": "2.", "why": "0.75·1 + 0.25·5.",
             "key": {"parts": [{"label": None, "value": 2, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "The start picks the valley",
        "segment": (71, 101),
        "figures": [{"t": 84.5, "caption": "Same start, different batch order: barrier 0.02. Shared first 300 steps: "
                                           "0.001, and the midpoint (2.13) beats both ends."},
                    {"t": 100.5, "caption": "Reordering B's hidden units to match A's only lowers the barrier to 0.92."}],
        "body": [
            """<p>Two runs from the <i>same</i> initial weights that only see the minibatches in a different order end
in the same valley: barrier 0.02. Two runs that share their first 300 steps and then split have no barrier at all
(0.001), and their average is even slightly better than either (2.13 vs 2.15). This is <b>linear mode
connectivity</b>: after a short shared start, later training stays inside one valley.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>That is why <b>weight averaging</b> works for runs that share a start (fine-tunes of the same
pretrained model, or checkpoints of one run) and fails for independent runs. Part of the barrier between independent
runs comes from symmetry: reordering a layer's hidden units gives the same function with different weights. Matching
B's 128 hidden units to A's (same loss, difference 0) lowers the barrier only from 1.04 to 0.92 here: the matched
units correlate just 0.38, and the character embeddings differ too.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Early training chooses the valley; later training explores
inside it. Average weights only within a valley.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Two runs shared their first 300 steps. What was the barrier between them?",
             "answer": "0.001.", "why": "land.py: highest point 2.150, ends 2.148 and 2.150.",
             "key": {"parts": [{"label": None, "value": 0.001, "tol": 0.001, "unit": None}]}},
            {"kind": "tf", "q": "“Averaging the weights of two independently initialised networks usually gives a "
                                "network as good as both.”",
             "answer": "False.", "why": "Here the average scored 3.18 against 2.15 for each.", "key": {"value": False}},
            {"kind": "short", "q": "Why can permuting a layer's hidden units change the weights without changing the "
                                   "function?",
             "answer": "Units within a layer have no fixed order: reordering the rows of the incoming weights and the "
                       "columns of the outgoing weights in the same way computes exactly the same outputs.",
             "why": "The sum over hidden units doesn't depend on their order."},
        ],
    },
    {
        "title": "In code",
        "segment": (101, 119),
        "figures": [{"t": 106.5, "caption": "Mix the two weight vectors, load, measure."}],
        "body": [
            """<p>Flatten both models' parameters into vectors, form (1 − α) w<sub>A</sub> + α w<sub>B</sub> for 21
values of α, load each into a model and evaluate the held-out loss.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Loss along the line between two weight vectors.",
             "code": """for a in np.linspace(0, 1, 21):
    load(model, (1 - a) * w_A + a * w_B)
    losses.append(held_out_loss(model))
barrier = max(losses) - (losses[0] + losses[-1]) / 2""",
             "answer": "land.py: 1.04 between independent runs, 0.001 between runs that share 300 steps.",
             "why": "The barrier compares the line's peak with its ends."},
        ],
    },
]
