"""Study guide content for Math for Machine Learning, Properly, episode 3: Eigenvectors.

Build:  python framework/study_guide.py math-ml m03 --video math-ml/media/videos/m03_scene/1080p60/EigenVideo.mp4
Every number comes from code/m03_eigenvectors/eigen.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 3",
    "title": "Eigenvectors",
    "tagline": "The directions a matrix only stretches",
    "duration": "2:33",
    "intro": """<p>An <b>eigenvector</b> of a matrix is a direction the matrix only stretches; the stretch factor is its
<b>eigenvalue</b>. This lesson finds them by hand, then by <b>power iteration</b>, and uses them to explain three
things in real models: why a vector pushed through many layers explodes or fades, why rotations (complex eigenvalues
of size 1) keep lengths forever, and why rotary position embeddings make attention depend only on relative
position.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–2 (Bases and Dimension, Matrices as
Maps). Code: <code>code/m03_eigenvectors</code> (NumPy, PyTorch and transformers; uses GPT-2 small's weights and
Qwen2.5-0.5B's config; runs in under a minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Eigenvectors and eigenvalues",
        "segment": (8, 39),
        "figures": [{"t": 15.0, "caption": "Under [[2, 1], [1, 2]] most arrows turn; the two along the dashed lines "
                                           "only stretch."},
                    {"t": 38.5, "caption": "(1, 1) → (3, 3): eigenvalue 3. (1, −1) → (1, −1): eigenvalue 1. "
                                           "(1, 0) → (2, 1): turned."}],
        "body": [
            """<p>A non-zero vector v is an <b>eigenvector</b> of a square matrix A if Av = λv for some number λ, its
<b>eigenvalue</b>: A only stretches v (or shrinks or flips it, if |λ| &lt; 1 or λ &lt; 0). For A = [[2, 1], [1, 2]],
A(1, 1) = (3, 3) = 3·(1, 1), so λ = 3; A(1, −1) = (1, −1), so λ = 1. A(1, 0) = (2, 1) points elsewhere: (1, 0) is not
an eigenvector.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Any vector is a mix of eigenvectors, here (1, 0) = ½(1, 1) + ½(1, −1), and A acts on each part
separately: it multiplies the first by 3 and the second by 1. So the eigenvectors say what A does to everything.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Av = λv: along an eigenvector, a matrix is just a number.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A = [[2, 1], [1, 2]]. What is A(1, 1)'s first coordinate, and so the eigenvalue?",
             "answer": "3.", "why": "2·1 + 1·1 = 3, and A(1, 1) = (3, 3) = 3·(1, 1).",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "[[5, 0], [0, 2]] is diagonal. What is its largest eigenvalue?",
             "answer": "5.", "why": "For a diagonal matrix the eigenvectors are the axes and the eigenvalues the "
                                    "diagonal entries.",
             "key": {"parts": [{"label": None, "value": 5, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“(1, 0) is an eigenvector of [[2, 1], [1, 2]].”",
             "answer": "False.", "why": "It maps to (2, 1), which is not a multiple of (1, 0).", "key": {"value": False}},
        ],
    },
    {
        "title": "Power iteration",
        "segment": (39, 59),
        "figures": [{"t": 58.0, "caption": "Multiply and rescale: the angle to (1, 1) falls 45°, 18.4°, 6.3°, 2.1°, "
                                           "0.7°."}],
        "body": [
            """<p>Multiply any starting vector by A again and again, rescaling to length 1 each time. Each step
multiplies the part along the top eigenvector by λ₁ and the rest by smaller eigenvalues, so the top part wins. Starting
from (1, 0) with A = [[2, 1], [1, 2]], the angle to (1, 1) goes 45°, 18.43°, 6.34°, 2.12°, 0.71°: its tangent is divided
by λ₁/λ₂ = 3 every step.</p>""",
            '{fig0}',
            """<p>This is <b>power iteration</b>. It needs only matrix–vector products, so it works on matrices far too
big to decompose, and its speed is set by the ratio λ₂/λ₁: the closer to 1, the slower.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Repeated multiplication pulls every vector towards the top
eigenvector, at a rate set by λ₂/λ₁.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With λ₁ = 3 and λ₂ = 1, by what factor does the error (the tangent of the angle) "
                                    "shrink each step?",
             "answer": "3.", "why": "λ₁ / λ₂ = 3.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "mc", "q": "Which pair of eigenvalues makes power iteration converge slowest?",
             "options": ["λ₁ = 10, λ₂ = 1", "λ₁ = 3, λ₂ = 1", "λ₁ = 2, λ₂ = 1.9", "λ₁ = 5, λ₂ = 0"],
             "answer": "C.", "why": "λ₂/λ₁ = 0.95 is closest to 1.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "Deep products explode or fade",
        "segment": (59, 79),
        "figures": [{"t": 78.5, "caption": "A vector through 50 random layers: scale 0.9 fades to 0.0045, 1.1 grows to "
                                           "103, 1.0 stays near 1 (log scale)."}],
        "body": [
            """<p>A deep network multiplies by one matrix per layer. If the matrices' eigenvalues have size about s, a
vector's length changes by roughly s per layer, so after L layers by about s<sup>L</sup>. With 50 random 768×768 layers
(entries of size s/√768, whose eigenvalues fill a disc of radius about s), eigen.py measured a final length of 0.00454
for s = 0.9 (0.9<sup>50</sup> = 0.0052), 103 for s = 1.1 (1.1<sup>50</sup> = 117) and 0.88 for s = 1.</p>""",
            '{fig0}',
            """<p>That is why weights are initialised with a carefully chosen scale (episode 11), and why residual
connections and normalisation help: they keep the effective multiplier near 1.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Through many layers, lengths scale like (eigenvalue
size)<sup>depth</sup>: below 1 they vanish, above 1 they explode.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Roughly what is 0.9 to the power 50? (two significant figures)",
             "answer": "About 0.0052.", "why": "0.9^50 = e^(50 ln 0.9) = e^(−5.27).",
             "key": {"parts": [{"label": None, "value": 0.0052, "tol": 0.0003, "unit": None}]}},
            {"kind": "number", "q": "In eigen.py, how long is the vector after 50 layers at scale 1.1?",
             "answer": "103.", "why": "Measured; 1.1^50 = 117 is the rough prediction.",
             "key": {"parts": [{"label": None, "value": 103, "tol": 1, "unit": None}]}},
        ],
    },
    {
        "title": "Rotations and rotary position embeddings",
        "segment": (79, 124),
        "figures": [{"t": 93.5, "caption": "A 30° rotation has complex eigenvalues 0.866 ± 0.5i, of size 1."},
                    {"t": 109.5, "caption": "RoPE in Qwen2.5: 32 pairs per head, each rotating at its own speed, "
                                            "periods 6.3 to 4.1 million tokens."},
                    {"t": 123.5, "caption": "The same score for positions (5, 2), (103, 100) and (1003, 1000)."}],
        "body": [
            """<p>A rotation turns every direction, so it has no real eigenvectors. Its eigenvalues are complex:
cos θ ± i sin θ, which for 30° is 0.866 ± 0.5i. Their size is exactly 1, so a rotation never changes lengths, however
many times you apply it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Rotary position embeddings</b> (RoPE) use this. They split each query and key into pairs of numbers
and rotate pair i by position × θ<sub>i</sub>, with θ<sub>i</sub> = base<sup>−2i/d</sup>. In Qwen2.5-0.5B the head size
is d = 64, so 32 pairs, and the base is 10<sup>6</sup>: the fastest pair turns once every 6.28 tokens, the slowest once
every 4.08 million.</p>""",
            '{fig2}',
            """<p>The score between a query rotated to position m and a key rotated to position n only sees the angle
between them, which depends on m − n. eigen.py checks it: positions (5, 2), (103, 100) and (1003, 1000) give the same
score, 4.40925.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Complex eigenvalues of size 1 = rotation: nothing grows or
shrinks, only angles change. RoPE turns this into relative positions.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the size of each eigenvalue of a rotation matrix?",
             "answer": "1.", "why": "cos²θ + sin²θ = 1.",
             "key": {"parts": [{"label": None, "value": 1, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "Qwen2.5-0.5B's heads have 64 numbers. How many rotating pairs does RoPE use per "
                                    "head?",
             "answer": "32.", "why": "64 / 2.",
             "key": {"parts": [{"label": None, "value": 32, "tol": 0.5, "unit": None}]}},
            {"kind": "number", "q": "The fastest RoPE pair rotates 1 radian per token. After how many tokens does it "
                                    "complete a full turn? (two decimals)",
             "answer": "6.28.", "why": "2π / 1.",
             "key": {"parts": [{"label": None, "value": 6.28, "tol": 0.01, "unit": None}]}},
            {"kind": "short", "q": "With RoPE, why does the score for positions (103, 100) equal the score for (5, 2)?",
             "answer": "Both vectors are rotated; the dot product only depends on the angle between them, which "
                       "depends only on the difference of positions (3 in both cases).",
             "why": "Rotating both vectors by the same extra amount doesn't change their dot product."},
        ],
    },
    {
        "title": "Power iteration on a real matrix, in code",
        "segment": (124, 153),
        "figures": [{"t": 141.5, "caption": "On GPT-2's embedding covariance, the estimate reaches the top eigenvalue "
                                            "0.21092 within 1e-6 in 10 steps; λ₂/λ₁ = 0.455."}],
        "body": [
            """<p>The covariance of GPT-2's centred token embeddings is a 768×768 matrix (its eigenvectors are the PCA
directions of episode 5). Power iteration from a random vector reaches its top eigenvalue, 0.21092, to within one part
in a million after only 10 steps, because the second eigenvalue (0.09588) is less than half the first: the error shrinks
by about 0.455 per step.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Multiply, normalise, repeat: the simplest eigen-solver,
and the one that scales to huge matrices.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many power-iteration steps did eigen.py need to reach GPT-2's top covariance "
                                    "eigenvalue within 1e-6?",
             "answer": "10.", "why": "Measured; fast because λ₂/λ₁ = 0.455.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0.5, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Power iteration for the top eigenvalue of a symmetric "
                                  "matrix <code>C</code>.",
             "code": """v = np.random.randn(len(C))
for step in range(10):
    v = C @ v
    v /= np.linalg.norm(v)
top = v @ C @ v""",
             "answer": "Compare with np.linalg.eigh(C)[0][-1]; eigen.py gets 0.21092 both ways.",
             "why": "v @ C @ v is the stretch along the (unit) direction found."},
        ],
    },
]
