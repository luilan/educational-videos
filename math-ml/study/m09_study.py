"""Study guide content for Math for Machine Learning, Properly, episode 9: Curvature and the Hessian.

Build:  python framework/study_guide.py math-ml m09 --video math-ml/media/videos/m09_scene/1080p60/HessianVideo.mp4
Every number comes from code/m09_hessian/hess.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 9",
    "title": "Curvature and the Hessian",
    "tagline": "Second derivatives, sharpness, and the edge of stability",
    "duration": "2:06",
    "intro": """<p>The <b>Hessian</b> is the matrix of second derivatives: it says how the gradient changes, that is, the
curvature of the loss. Its top eigenvalue, the <b>sharpness</b>, sets the largest stable step (episode 7). We compute it
for networks without ever forming the Hessian, using <b>Hessian-vector products</b> and power iteration, and watch it
during training: gradient descent drifts to the sharpest region its learning rate allows, about 2/lr.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3 (Eigenvectors), 6 (Derivatives as Linear
Maps) and 7 (Gradient Descent, Properly). Code: <code>code/m09_hessian</code> (NumPy and PyTorch; about 25 minutes on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The Hessian and sharpness",
        "segment": (8, 39),
        "figures": [{"t": 18.5, "caption": "The gradient is the slope; the Hessian says how the slope changes."},
                    {"t": 38.0, "caption": "f = x² + 3xy + 5y²: Hessian [[2, 3], [3, 10]], curvature 11 along the steep "
                                           "direction and 1 along the flat one."}],
        "body": [
            """<p>The <b>Hessian</b> of a function of n variables is the n×n matrix of second derivatives,
H<sub>ij</sub> = ∂²f/∂x<sub>i</sub>∂x<sub>j</sub>. It is symmetric, so it has real eigenvalues and orthogonal
eigenvectors: the eigenvalue is the curvature along its eigenvector. The largest eigenvalue is called the
<b>sharpness</b>.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>For f = x² + 3xy + 5y²: ∂²f/∂x² = 2, ∂²f/∂x∂y = 3, ∂²f/∂y² = 10, so H = [[2, 3], [3, 10]]. Its
eigenvalues are 11 and 1 (trace 12, determinant 11). By episode 7, gradient descent on it is stable only for
lr &lt; 2/11.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Hessian eigenvalues = curvatures; the top one (sharpness)
caps the stable learning rate at 2/sharpness.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "f = x² + 3xy + 5y². What is ∂²f/∂y²?",
             "answer": "10.", "why": "∂f/∂y = 3x + 10y, then differentiate by y.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "H = [[2, 3], [3, 10]] has eigenvalues 11 and 1. What is the largest stable "
                                    "gradient-descent step? (three decimals)",
             "answer": "0.182.", "why": "2/11.",
             "key": {"parts": [{"label": None, "value": 0.182, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "A 2×2 Hessian has trace 12 and determinant 11. What is its larger eigenvalue?",
             "answer": "11.", "why": "λ₁ + λ₂ = 12 and λ₁λ₂ = 11 give 11 and 1.",
             "key": {"parts": [{"label": None, "value": 11, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Hessian-vector products and power iteration",
        "segment": (39, 68),
        "figures": [{"t": 54.5, "caption": "H v = ∇(∇L · v): two backward passes; it matches the full Hessian of a "
                                           "247-weight network to 8e-16."},
                    {"t": 67.5, "caption": "Power iteration on Hessian-vector products: sharpness 0.31 for a "
                                           "15,697-weight model at initialisation."}],
        "body": [
            """<p>A network with a million weights has a Hessian with 10¹² entries: far too many to store. But
H v = ∇<sub>w</sub>(∇<sub>w</sub>L · v): take the gradient keeping its computation graph, dot it with v, and
differentiate again. That costs about two backward passes and never forms H. On a 247-weight network it agrees with
the full Hessian (61,009 entries) to 8×10⁻¹⁶.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Power iteration (episode 3) only needs products H v, so it finds the top eigenvalue of a huge Hessian
cheaply. For a character model with 15,697 weights, the sharpness at initialisation is 0.310. (At random points a
Hessian also has many negative eigenvalues: 120 of 247 for the small network. Power iteration finds the eigenvalue of
largest size, which here is the positive sharpness.)</p>""",
            """<div class="box key"><b class="t">Key idea</b>You can multiply by the Hessian without building it, and
that's enough for its top eigenvalues.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many entries has the Hessian of a network with 15,697 weights?",
             "answer": "246,395,809.", "why": "15,697².",
             "key": {"parts": [{"label": None, "value": 246395809, "tol": 1, "unit": None}]}},
            {"kind": "mc", "q": "What does one Hessian-vector product cost, roughly?",
             "options": ["One forward pass", "About two backward passes", "n backward passes", "Forming H first"],
             "answer": "B.", "why": "Gradient with graph, then a gradient of the dot product.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "The edge of stability",
        "segment": (68, 110),
        "figures": [{"t": 82.0, "caption": "lr 1: the sharpness climbs from 0.31 to 2.72, then settles just above the "
                                           "limit 2/lr = 2."},
                    {"t": 99.0, "caption": "lr 2 (limit 1): around 1.4; lr 0.5 (limit 4): still climbing, 3.53 after "
                                           "1000 steps."}],
        "body": [
            """<p>Train the character model with full-batch gradient descent and measure the sharpness every 50 steps.
At lr 1 (stability limit 2/lr = 2), it rises from 0.31 to 2.72 within 100 steps, then settles at 2.13–2.31 for the rest
of training. At lr 2 (limit 1) it hovers between 1.15 and 1.53. At lr 0.5 (limit 4) it keeps climbing, reaching 3.53
after 1000 steps.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Training drifts towards sharper regions until the sharpness reaches about 2/lr, then stays near that
edge instead of diverging: the <b>edge of stability</b> (Cohen et al., 2021). The loss keeps falling (to 1.50 at lr 1,
1.35 at lr 2, 1.70 at lr 0.5). So the learning rate does more than set the speed: it limits how sharp a region
training can settle in. Larger steps keep the network in flatter regions.</p>""",
            """<div class="box key"><b class="t">Key idea</b>With full-batch gradient descent, sharpness rises to about
2/lr and stays there.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Training with lr = 0.25. Near what sharpness would you expect it to settle?",
             "answer": "About 8.", "why": "2 / 0.25.",
             "key": {"parts": [{"label": None, "value": 8, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "At lr 1, what was the highest sharpness measured (at step 100)? (two decimals)",
             "answer": "2.72.", "why": "hess.py, then it settled at 2.13–2.31.",
             "key": {"parts": [{"label": None, "value": 2.72, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“Episode 7's rule says the loss must explode once the sharpness passes 2/lr, and it "
                                "always does in networks.”",
             "answer": "False.", "why": "The rule is exact for fixed quadratics; in networks the curvature changes as "
                                       "the weights move, and training self-stabilises near 2/lr.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "In code",
        "segment": (110, 127),
        "figures": [{"t": 116.5, "caption": "Gradient with create_graph, dot with v, differentiate again: H v."}],
        "body": [
            """<p><code>create_graph=True</code> keeps the computation of the gradient differentiable, so a second
<code>torch.autograd.grad</code> of the dot product gives H v.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Top Hessian eigenvalue by power iteration on HVPs.",
             "code": """v = [torch.randn_like(p) for p in params]
for _ in range(30):
    norm = torch.sqrt(sum((x**2).sum() for x in v))
    v = [x / norm for x in v]
    Hv = hvp(loss_fn, params, v)
    lam = sum((h * x).sum() for h, x in zip(Hv, v))
    v = list(Hv)""",
             "answer": "hess.py: 0.310 for the character model at initialisation.",
             "why": "v · Hv with unit v converges to the top eigenvalue."},
        ],
    },
]
