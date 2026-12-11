"""Study guide content for Math for Machine Learning, Properly, episode 8: Momentum and Adam.

Build:  python framework/study_guide.py math-ml m08 --video math-ml/media/videos/m08_scene/1080p60/AdamVideo.mp4
Every number comes from code/m08_momentum_adam/opt.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 8",
    "title": "Momentum and Adam",
    "tagline": "Averaging gradients, and a step size for every weight",
    "duration": "2:04",
    "intro": """<p>Plain gradient descent zigzags across narrow valleys and crawls along them (episode 7).
<b>Momentum</b> follows a running sum of gradients, so the zigzag cancels and the steady direction accumulates.
<b>Adam</b> also divides each weight's step by the root of its average squared gradient, so every weight moves at a
similar rate, and corrects the averages' bias at the start. Neither always wins: on a real task the learning rate
matters as much as the choice.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 7 (Gradient Descent, Properly). Code:
<code>code/m08_momentum_adam</code> (NumPy and PyTorch; about 25 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Momentum",
        "segment": (8, 48),
        "figures": [{"t": 28.0, "caption": "Gradients flip sign across the valley (they cancel in the sum) and agree "
                                           "along it (they add up)."},
                    {"t": 47.5, "caption": "Condition number 100: plain gradient descent 346 steps, tuned momentum 56, "
                                           "β = 0.9 with lr 0.1: 598."}],
        "body": [
            """<p><b>Momentum</b> (the heavy ball): v ← βv + ∇L, w ← w − lr·v. The velocity v is a decaying sum of past
gradients. Across a narrow valley successive gradients alternate in sign and largely cancel; along it they point the
same way and accumulate, up to 1/(1 − β) times a single gradient.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On a bowl with curvatures 1 and 0.01 (condition number κ = 100), cutting the loss a million-fold took
plain gradient descent 346 steps at its best step. Momentum with its optimal settings for a quadratic (lr =
4/(√λ<sub>max</sub> + √λ<sub>min</sub>)² = 3.31, β = ((√κ − 1)/(√κ + 1))² = 0.67) took 56: its rate depends on √κ instead
of κ. With the popular β = 0.9 but lr 0.1 it took 598: momentum only helps with matching settings.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Momentum averages away oscillation and accelerates
consistent directions; tuned, it needs about √κ instead of κ steps.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With β = 0.9 and a constant gradient g, the velocity approaches what multiple of g?",
             "answer": "10.", "why": "1/(1 − β) = 1/0.1.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "κ = 100. What is the optimal heavy-ball β = ((√κ − 1)/(√κ + 1))²? (three decimals)",
             "answer": "0.669.", "why": "(9/11)² = 0.669.",
             "key": {"parts": [{"label": None, "value": 0.669, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Adam and bias correction",
        "segment": (48, 88),
        "figures": [{"t": 66.5, "caption": "Adam divides each weight's averaged gradient by the root of its averaged "
                                           "square: 122 steps on the bowl at lr 0.3."},
                    {"t": 80.5, "caption": "Bias correction: on the first step every weight moves by exactly lr; without "
                                           "it, by 3.16 × lr."}],
        "body": [
            """<p><b>Adam</b> keeps two running averages per weight: m ← β₁m + (1 − β₁)g of the gradient and
v ← β₂v + (1 − β₂)g² of its square (usually β₁ = 0.9, β₂ = 0.999), and steps w ← w − lr · m̂/(√v̂ + ε). Dividing by √v
makes the step roughly lr whatever the gradient's scale, so a weight with tiny gradients moves as fast as one with
huge gradients. On the κ = 100 bowl, Adam with lr 0.3 took 122 steps.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Because m and v start at 0, early averages are too small: after one step m = 0.1g and v = 0.001g².
<b>Bias correction</b> divides by (1 − β<sup>t</sup>): m̂ = g and v̂ = g², so the first step is exactly lr·sign(g)
(opt.py: every weight moved 0.01000 with lr = 0.01). Without the correction it would be 0.1/√0.001 = 3.16 × lr. Adam
written by hand matched torch.optim.Adam to 9×10⁻⁶ after 200 steps.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Adam = momentum + a per-weight scale 1/√(average g²) +
bias correction for the zero start.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "After one step with β₁ = 0.9, m = 0.1g. What does the bias correction divide by? "
                                    "(two decimals)",
             "answer": "0.10.", "why": "1 − 0.9¹ = 0.1, giving m̂ = g.",
             "key": {"parts": [{"label": None, "value": 0.1, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "A weight's gradient is always 0.001. With lr = 0.01 and bias correction, how far "
                                    "does Adam move it on step 1?",
             "answer": "0.01.", "why": "m̂/√v̂ = 0.001/0.001 = 1, times lr.",
             "key": {"parts": [{"label": None, "value": 0.01, "tol": 0.0001, "unit": None}]}},
            {"kind": "tf", "q": "“With Adam, a weight with 1000× larger gradients moves 1000× further per step.”",
             "answer": "False.", "why": "Dividing by √v cancels the scale; both move about lr.", "key": {"value": False}},
        ],
    },
    {
        "title": "On a real task",
        "segment": (88, 124),
        "figures": [{"t": 107.5, "caption": "Character model, 300 full-batch steps, best learning rate each: SGD 2.221, "
                                            "Adam 2.197, momentum 2.151."},
                    {"t": 114.0, "caption": "The Adam update in five lines."}],
        "body": [
            """<p>A character model of Shakespeare (3 previous characters → next) trained for 300 full-batch steps, each
optimiser at the best of four learning rates. Held-out loss: plain gradient descent 2.221 (lr 3), Adam 2.197 (lr
0.003), momentum 2.151 (lr 1). Here momentum wins. Across learning rates the spread within one optimiser (2.15 to 2.54
for momentum) is larger than the spread between the best of each.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Adam is the default for transformers because it is robust across very different weights (embeddings,
attention, norms) and needs less tuning, not because it beats a tuned alternative everywhere.</p>""",
            """<div class="box key"><b class="t">Key idea</b>No optimiser always wins; tune the learning rate first.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Which held-out loss did momentum reach at its best learning rate? (three decimals)",
             "answer": "2.151.", "why": "opt.py, lr 1.",
             "key": {"parts": [{"label": None, "value": 2.151, "tol": 0.001, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Adam for one weight tensor.",
             "code": """m = b1 * m + (1 - b1) * g
v = b2 * v + (1 - b2) * g**2
m_hat = m / (1 - b1**t)
v_hat = v / (1 - b2**t)
w -= lr * m_hat / (v_hat**0.5 + eps)""",
             "answer": "opt.py runs this for every parameter and matches torch.optim.Adam to 9e-6 after 200 steps.",
             "why": "t counts steps from 1."},
        ],
    },
]
