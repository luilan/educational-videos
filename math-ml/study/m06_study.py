"""Study guide content for Math for Machine Learning, Properly, episode 6: Derivatives as Linear Maps.

Build:  python framework/study_guide.py math-ml m06 --video math-ml/media/videos/m06_scene/1080p60/JacobianVideo.mp4
Every number comes from code/m06_jacobians/jac.py (results.json) or from the arithmetic shown. Timings are from one
machine (8 CPU threads) and will differ on yours; the ratios are what matters.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 6",
    "title": "Derivatives as Linear Maps",
    "tagline": "The Jacobian, and why backpropagation is cheap",
    "duration": "2:29",
    "intro": """<p>For a function from n numbers to m numbers, the derivative at a point is an m×n matrix, the
<b>Jacobian</b>: the best linear approximation of the function near that point. The chain rule says the Jacobian of
a composition is the product of the Jacobians. Backpropagation is that product, multiplied in the cheap order: one
backward pass gives all 124 million partial derivatives of GPT-2's loss for about 3.3 times the cost of one forward
pass.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–5 and the Foundations episodes on
gradients and autograd. Code: <code>code/m06_jacobians</code> (NumPy, PyTorch, transformers; about a minute on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The Jacobian",
        "segment": (8, 45),
        "figures": [{"t": 20.5, "caption": "n numbers in, m numbers out: the derivative is an m × n matrix."},
                    {"t": 43.5, "caption": "f(x, y) = (x²y, x + 3y) at (1, 2): J·step predicts (0.35, −0.05); the true "
                                           "change is (0.3595, −0.05)."}],
        "body": [
            """<p>The <b>Jacobian</b> of f: ℝⁿ → ℝᵐ at a point p has entry (i, j) = ∂f<sub>i</sub>/∂x<sub>j</sub>: row i is
the gradient of output i. Near p, f(p + h) ≈ f(p) + J h: the Jacobian is the linear map that best matches f there.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>For f(x, y) = (x²y, x + 3y), J = [[2xy, x²], [1, 3]], which at (1, 2) is [[4, 1], [1, 3]]. For the step
h = (0.1, −0.05), J h = (0.35, −0.05), while the true change is (0.3595, −0.05). The error, 0.0095, comes from the
curvature of x²y and shrinks like the square of the step.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Derivative = Jacobian = the best linear map near a point;
row i is the gradient of output i.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "f(x, y) = (x²y, x + 3y). What is ∂(x²y)/∂x at (1, 2)?",
             "answer": "4.", "why": "2xy = 2·1·2.",
             "key": {"parts": [{"label": None, "value": 4, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "A function takes 768 numbers to 50,257 numbers. How many entries has its Jacobian?",
             "answer": "38,597,376.", "why": "50,257 × 768.",
             "key": {"parts": [{"label": None, "value": 38597376, "tol": 1, "unit": None}]}},
            {"kind": "number", "q": "With J = [[4, 1], [1, 3]], what change in the first output does the step (0.1, 0) "
                                    "predict?",
             "answer": "0.4.", "why": "4·0.1 + 1·0.",
             "key": {"parts": [{"label": None, "value": 0.4, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "A layer's Jacobian",
        "segment": (45, 60),
        "figures": [{"t": 59.5, "caption": "tanh(Wx + b): J = diag(1 − y²)·W; finite differences agree to 8e-11, "
                                           "autograd to 3e-17."}],
        "body": [
            """<p>For a layer y = tanh(Wx + b), the chain rule inside the layer gives J = diag(1 − y²) W: W, with row i
multiplied by tanh's slope 1 − y<sub>i</sub>² at that output. jac.py checks it against <b>finite differences</b>
(nudge each input by ±10⁻⁶ and divide), which agree to 8×10⁻¹¹, and against autograd, which agrees to 3×10⁻¹⁷
(rounding).</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>An elementwise nonlinearity contributes a diagonal Jacobian;
a linear layer contributes its weight matrix.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "tanh's slope is 1 − y². What is it where the output is y = 0.5?",
             "answer": "0.75.", "why": "1 − 0.25.",
             "key": {"parts": [{"label": None, "value": 0.75, "tol": 0.001, "unit": None}]}},
            {"kind": "short", "q": "Why does finite differencing agree only to about 10⁻¹¹, not to 10⁻¹⁷?",
             "answer": "It divides a tiny difference of two nearly equal numbers by a tiny step, so rounding error and "
                       "the curvature term both remain.", "why": "Autograd applies the exact derivative rules."},
        ],
    },
    {
        "title": "The chain rule is a matrix product",
        "segment": (60, 95),
        "figures": [{"t": 74.0, "caption": "J₂ (2×4) · J₁ (4×3) = J (2×3), equal to the composition's Jacobian to 2e-16."},
                    {"t": 94.0, "caption": "A loss makes the last Jacobian a single row: multiply backwards (reverse "
                                           "mode) and every step is row × matrix."}],
        "body": [
            """<p>For a composition g(f(x)), J<sub>g∘f</sub>(x) = J<sub>g</sub>(f(x)) · J<sub>f</sub>(x). A deep network
is a chain of layers, so its Jacobian is a product of one Jacobian per layer: J = J<sub>L</sub> ⋯ J<sub>2</sub>
J<sub>1</sub>.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Matrix products are associative, so the order of multiplication is free, but the cost is not. A loss
is one number, so J<sub>L</sub> is a single row. Multiplying from the left keeps a single row at every step (a
vector-Jacobian product): that is <b>reverse mode</b>, backpropagation, and it gives the whole gradient in one pass.
Multiplying from the right (Jacobian-vector products, <b>forward mode</b>) carries one input direction per pass, so the
full gradient needs one pass per input.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Backprop = the chain rule's matrix product, evaluated from
the scalar loss backwards, one row at a time.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "J₂ is 2×4 and J₁ is 4×3. How many columns does J₂·J₁ have?",
             "answer": "3.", "why": "(2×4)·(4×3) = 2×3.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.5, "unit": None}]}},
            {"kind": "mc", "q": "A network has 1,000,000 inputs and one scalar output. Which mode gives the full gradient "
                                "in one pass?",
             "options": ["Forward mode", "Reverse mode", "Both", "Neither"],
             "answer": "B.", "why": "Reverse mode carries the single output row backwards.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“Forward mode is cheaper when a function has few inputs and many outputs.”",
             "answer": "True.", "why": "It needs one pass per input; reverse mode one pass per output.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Measuring the difference",
        "segment": (95, 127),
        "figures": [{"t": 106.5, "caption": "1000 inputs: reverse mode 0.52 ms; forward mode 1,187 ms, 2,287× slower, "
                                            "same gradient."},
                    {"t": 126.0, "caption": "GPT-2: forward 0.18 s, forward + backward 0.59 s; forward mode would take "
                                            "about 256 days."}],
        "body": [
            """<p>On an MLP with 1000 inputs and one output, one reverse pass took 0.52 ms; 1000 forward-mode passes took
1,187 ms, 2,287 times longer, for the same gradient (difference 8×10⁻⁸ in float32).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>GPT-2 small has 124,439,808 parameters. On 256 tokens, a forward pass took 0.178 s and forward +
backward 0.585 s: every partial derivative of the loss for 3.3 times the cost of the forward pass. (The usual rule of
thumb is 2–3× for the backward pass alone.) Forward mode would need one pass per parameter: 124 million × 0.178 s ≈ 256
days.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Reverse mode's cost doesn't grow with the number of
parameters; that is what makes training large models possible.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Forward + backward took 0.585 s and forward 0.178 s. How many times the forward "
                                    "cost is that? (one decimal)",
             "answer": "3.3.", "why": "0.585 / 0.178 = 3.29.",
             "key": {"parts": [{"label": None, "value": 3.3, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "1000 forward-mode passes took 1,187 ms and one reverse pass 0.52 ms. About how many "
                                    "times slower is forward mode? (nearest hundred)",
             "answer": "About 2,300.", "why": "1187 / 0.52 ≈ 2,283 (2,287 with unrounded times).",
             "key": {"parts": [{"label": None, "value": 2300, "tol": 50, "unit": None}]}},
        ],
    },
    {
        "title": "In code",
        "segment": (127, 149),
        "figures": [{"t": 137.0, "caption": "vjp: forward plus a backward function; jvp: one input direction forward."}],
        "body": [
            """<p><code>torch.func.vjp(f, x)</code> runs f and returns a function that multiplies a row vector by the
Jacobian; calling it with 1.0 for a scalar loss gives the gradient. <code>torch.func.jvp(f, (x,), (d,))</code> pushes
one input direction d forward and returns J d.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Check that reverse and forward mode give the same gradient.",
             "code": """loss, back = vjp(net, x)
g_rev = back(torch.tensor(1.0))[0]
g_fwd = torch.stack([jvp(net, (x,), (e,))[1] for e in torch.eye(len(x))])
print((g_rev - g_fwd).abs().max())""",
             "answer": "jac.py: about 8e-8 (float32 rounding) for 1000 inputs.",
             "why": "Each jvp with a basis vector e gives one partial derivative."},
        ],
    },
]
