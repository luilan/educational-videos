"""Study guide content for Math for Machine Learning, Properly, episode 2: Matrices as Maps.

Build:  python framework/study_guide.py math-ml m02 --video math-ml/media/videos/m02_scene/1080p60/MapsVideo.mp4
Every number comes from code/m02_matrices_as_maps/maps.py (results.json; GPT-2 small, layer 0 attention) or from the
arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 2",
    "title": "Matrices as Maps",
    "tagline": "What a matrix does to space, and what an attention head can see",
    "duration": "2:26",
    "intro": """<p>This lesson reads a matrix as a <b>map</b>: a function that moves every point of space. The
<b>determinant</b> measures how it changes areas and volumes, <b>rank</b> says how many dimensions survive, and
<b>composing</b> two maps is multiplying their matrices. Then we apply it to attention: each GPT-2 head compares tokens
through a 768×768 matrix of rank 64, so it sees only a 64-direction slice of each token, and twelve heads together
cover 766 of the 768 directions.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (Bases and Dimension) and the Foundations
episode on attention. Code: <code>code/m02_matrices_as_maps</code> (NumPy, PyTorch and transformers; GPT-2 small,
about 500 MB, is downloaded once; runs in under a minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A matrix moves space; the determinant measures it",
        "segment": (8, 50),
        "figures": [{"t": 33.5, "caption": "The unit square under a shear, a 90° rotation and a stretch: determinants "
                                           "1, 1 and 3."},
                    {"t": 49.0, "caption": "[[1, 2], [0.5, 1]] has determinant 0: the plane lands on one line (rank 1) "
                                           "and two different points land on the same place."}],
        "body": [
            """<p>Multiplying a vector by a matrix sends it somewhere else, so a matrix is a <b>map</b> on the whole
space. Its columns tell you where the basis vectors go: [[1, 1], [0, 1]] keeps (1, 0) and sends (0, 1) to (1, 1), a
shear. The <b>determinant</b> is the factor by which areas (volumes in higher dimensions) change: for a 2×2 matrix
[[a, b], [c, d]] it is ad − bc.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>A shear and a rotation keep areas (determinant 1); the stretch [[2, 0], [0, 1.5]] multiplies them by
3. When the determinant is 0 the map flattens space: [[1, 2], [0.5, 1]] sends the whole plane onto one line, so its
rank is 1. Points that differ along the flattened direction, such as (1, 1) and (−1, 2), land on the same point. That
difference can't be recovered: the matrix has no inverse.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Determinant = area/volume factor. Determinant 0 = some
direction is lost: rank below full, no inverse.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the determinant of [[2, 0], [0, 1.5]]?",
             "answer": "3.", "why": "2 × 1.5 − 0 × 0 = 3.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "What is the determinant of [[1, 2], [0.5, 1]]?",
             "answer": "0.", "why": "1 × 1 − 2 × 0.5 = 0: the second row is half the first.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“A rotation changes the area of shapes.”",
             "answer": "False.", "why": "Rotations have determinant 1: they move shapes without resizing them.",
             "key": {"value": False}},
            {"kind": "number", "q": "A 3×3 matrix doubles every length along each of its three axes. By what factor "
                                    "does it change volumes?",
             "answer": "8.", "why": "Volume factor = determinant = 2 × 2 × 2.",
             "key": {"parts": [{"label": None, "value": 8, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Composition is multiplication, and order matters",
        "segment": (50, 65),
        "figures": [{"t": 64.0, "caption": "Rotate (1, 2) to (−2, 1), shear to (−1, 1): the same as one multiplication "
                                           "by AB. Shearing first gives BA, a different matrix."}],
        "body": [
            """<p>Doing map B and then map A is the single map AB: A(Bx) = (AB)x. With B = rotate 90° = [[0, −1], [1, 0]]
and A = shear = [[1, 1], [0, 1]], the point (1, 2) goes to (−2, 1) and then to (−1, 1), and AB = [[1, −1], [1, 0]] sends
(1, 2) straight to (−1, 1).</p>""",
            '{fig0}',
            """<p>Matrix multiplication is not commutative: BA = [[0, −1], [1, 1]] ≠ AB, because shearing then rotating
is a different map from rotating then shearing. Determinants multiply, though: det(AB) = det(A) · det(B). That is why a
deep network, a long product of layers, can shrink or blow up volumes (episode 3).</p>""",
            """<div class="box key"><b class="t">Key idea</b>AB means "B first, then A". Order matters; determinants
multiply.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A = [[1, 1], [0, 1]], B = [[0, −1], [1, 0]]. What is the first coordinate of "
                                    "A(B(1, 2))?",
             "answer": "−1.", "why": "B(1, 2) = (−2, 1); A(−2, 1) = (−2 + 1, 1) = (−1, 1).",
             "key": {"parts": [{"label": None, "value": -1, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "det(A) = 3 and det(B) = 0.5. What is det(AB)?",
             "answer": "1.5.", "why": "Determinants multiply: 3 × 0.5.",
             "key": {"parts": [{"label": None, "value": 1.5, "tol": 0.01, "unit": None}]}},
            {"kind": "mc", "q": "In the product AB applied to x, which map acts on x first?",
             "options": ["A", "B", "Both at once", "It depends on x"],
             "answer": "B.", "why": "(AB)x = A(Bx): B is nearest x.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "What an attention head can see",
        "segment": (65, 110),
        "figures": [{"t": 87.0, "caption": "x · W_Q · W_Kᵀ · yᵀ: the middle product is 768×768 but has rank at most "
                                           "64; in GPT-2's first layer, all 12 heads have rank exactly 64."},
                    {"t": 109.0, "caption": "Share of the token embeddings' variation in each head's 64 key directions: "
                                            "9.5–15.3%, against 8.3% for random directions."}],
        "body": [
            """<p>An attention head scores query token x against key token y with (x W_Q)(y W_K)ᵀ = x (W_Q W_Kᵀ) yᵀ.
In GPT-2 small, W_Q and W_K are 768×64, so W_Q W_Kᵀ is a 768×768 matrix, but a product can't have more rank than its
narrowest factor: <b>rank ≤ 64</b>. Measured: exactly 64 for all 12 heads of layer 0.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>So the score depends on y only through its 64 coordinates along the key directions. Changing y along
any of the other 704 directions leaves every score unchanged: the head is blind to it. The heads are not random about
it, though. 64 random directions would hold 64/768 = 8.3% of the variation in GPT-2's (layer-normed) token embeddings;
each head's key directions hold 9.5% to 15.3%, 12.0% on average.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A head compares tokens through a rank-64 map: it reads a
64-direction slice of each token and ignores the rest.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "W_Q is 768×64 and W_K is 768×64. What is the largest possible rank of W_Q W_Kᵀ?",
             "answer": "64.", "why": "The rank of a product is at most the smallest inner dimension.",
             "key": {"parts": [{"label": None, "value": 64, "tol": 0.5, "unit": None}]}},
            {"kind": "number", "q": "With 64 key directions out of 768, how many directions is a head blind to?",
             "answer": "704.", "why": "768 − 64.",
             "key": {"parts": [{"label": None, "value": 704, "tol": 0.5, "unit": None}]}},
            {"kind": "number", "q": "What share of the variation, in percent, would 64 random directions out of 768 "
                                    "hold on average?",
             "answer": "About 8.3%.", "why": "64 / 768 = 0.0833.",
             "key": {"parts": [{"label": None, "value": 8.3, "tol": 0.1, "unit": "%"}]}},
            {"kind": "short", "q": "Two key tokens differ only along a direction outside a head's 64 key directions. "
                                   "How does that head's score for them compare?",
             "answer": "They get identical scores from every query: the head can't tell them apart.",
             "why": "W_Kᵀ maps that difference to zero."},
        ],
    },
    {
        "title": "Many heads, in code",
        "segment": (110, 146),
        "figures": [{"t": 123.0, "caption": "12 heads × 64 directions: together rank 766 of 768."},
                    {"t": 134.0, "caption": "Multiply, count singular values, project: the whole measurement in five "
                                            "lines."}],
        "body": [
            """<p>One head sees a slice; twelve heads see twelve different slices, each its own low-rank comparison.
Stacking the 12 heads' key matrices gives a 768×768 matrix of rank 766: together the heads reach all but two
directions, and those two are almost unused (singular value 1.5 millionths of the largest).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>In code, the rank is the number of singular values clearly above zero, and the share a head sees is the
squared length of the embeddings projected onto an orthonormal basis of its key directions (from a QR
decomposition), divided by their total squared length.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Multi-head attention is many low-rank comparisons side by
side; together they cover nearly the whole space.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many directions do GPT-2's 12 first-layer heads reach together?",
             "answer": "766.", "why": "Rank of the 12 key matrices side by side, measured by maps.py.",
             "key": {"parts": [{"label": None, "value": 766, "tol": 0.5, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Measure the rank of one head's comparison matrix and the "
                                  "share of the embeddings <code>E</code> (centred) its keys see.",
             "code": """QK = Wq_h @ Wk_h.T
s = np.linalg.svd(QK, compute_uv=False)
rank = (s > s[0] * 1e-4).sum()
basis, _ = np.linalg.qr(Wk_h)
seen = ((E @ basis)**2).sum() / (E**2).sum()""",
             "answer": "maps.py does this for all 12 heads: rank 64, shares 9.5–15.3%.",
             "why": "QR turns the 64 key columns into an orthonormal basis, so projecting is one matrix product."},
        ],
    },
]
