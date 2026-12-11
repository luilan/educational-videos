"""Study guide content for Math for Machine Learning, Properly, episode 5: PCA.

Build:  python framework/study_guide.py math-ml m05 --video math-ml/media/videos/m05_scene/1080p60/PCAVideo.mp4
Every number comes from code/m05_pca/pca.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 5",
    "title": "PCA",
    "tagline": "The directions where data spreads out most",
    "duration": "2:11",
    "intro": """<p><b>Principal component analysis</b> finds the directions in which a cloud of points varies most. They
are the eigenvectors of the covariance matrix, which are the right singular vectors of the centred data, so PCA is
episodes 3 and 4 pointed at data. We use it to draw 40 word embeddings in two dimensions, and see how a single outlier
can take over the first component of GPT-2's activations.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–4. Code: <code>code/m05_pca</code>
(NumPy, PyTorch and transformers; GPT-2 small; about a minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Covariance and its eigenvectors",
        "segment": (8, 36),
        "figures": [{"t": 35.0, "caption": "200 points: the top eigenvector of the covariance points at 31° and holds "
                                           "91% of the variance."}],
        "body": [
            """<p>Centre the data (subtract the mean point) and form the <b>covariance matrix</b> C = XᵀX / n: entry
(i, j) is the average product of coordinates i and j. The variance of the data along a unit direction v is vᵀCv, so the
direction of largest variance is C's top eigenvector, and its eigenvalue is that variance. The next eigenvectors give
the largest variance in the directions left over, all at right angles.</p>""",
            '{fig0}',
            """<p>For 200 points stretched along a slanted line, C = [[2.91, 1.53], [1.53, 1.29]] with eigenvalues 3.84
and 0.36: the first principal component points at 31° and holds 3.84 / (3.84 + 0.36) = 91% of the variance.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Principal components = eigenvectors of the covariance;
eigenvalue = variance along that direction.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Covariance eigenvalues 3.84 and 0.36. What share of the variance does the first "
                                    "component hold, in percent?",
             "answer": "About 91%.", "why": "3.84 / 4.20 = 0.914.",
             "key": {"parts": [{"label": None, "value": 91, "tol": 0.6, "unit": "%"}]}},
            {"kind": "number", "q": "Points (1, 1), (−1, −1), (2, 2) and (−2, −2). What angle, in degrees, does the "
                                    "first principal component make with the x axis (between 0 and 180)?",
             "answer": "45°.", "why": "All the variation lies along the line y = x.",
             "key": {"parts": [{"label": None, "value": 45, "tol": 0.5, "unit": "°"}]}},
            {"kind": "tf", "q": "“You should centre the data before PCA.”",
             "answer": "True.", "why": "Otherwise the first direction mostly points at the mean, not at the spread.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Three routes, one answer",
        "segment": (36, 55),
        "figures": [{"t": 54.0, "caption": "GPT-2's embeddings: eigenvalues of the covariance = squared singular values "
                                           "/ n, to 4e-16."}],
        "body": [
            """<p>If the centred data is X = U S Vᵀ, then C = XᵀX / n = V (S²/n) Vᵀ. So the eigenvectors of C are the
columns of V (the right singular vectors) and each eigenvalue is σ²/n. In practice PCA is computed with the SVD of the
centred data, which is more accurate than forming C. On GPT-2's 50,257 embeddings both routes give 0.21092, 0.09588 and
0.08350, differing by 4×10⁻¹⁶.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>PCA = SVD of the centred data: directions = rows of Vᵀ,
variances = σ²/n.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The centred data matrix has 100 rows and top singular value 20. What is the top "
                                    "eigenvalue of the covariance XᵀX / n?",
             "answer": "4.", "why": "σ² / n = 400 / 100.",
             "key": {"parts": [{"label": None, "value": 4, "tol": 0.01, "unit": None}]}},
            {"kind": "mc", "q": "Which part of the SVD X = U S Vᵀ holds the principal directions?",
             "options": ["The columns of U", "The rows of Vᵀ", "The diagonal of S", "The rows of U"],
             "answer": "B.", "why": "C = V (S²/n) Vᵀ: the eigenvectors are V's columns, i.e. Vᵀ's rows.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "A map of words",
        "segment": (55, 71),
        "figures": [{"t": 70.0, "caption": "40 GPT-2 embeddings on their top two principal directions: four clean "
                                           "groups."}],
        "body": [
            """<p>Take the embeddings of 40 words in four groups (numbers, colours, days and months, countries), centre
them and project onto their top two principal directions. Those two directions hold only 33.5% of the variation of the
40 vectors, yet the groups separate cleanly: every word is nearer its own group's centre than any other (40 out of 40,
leaving the word out of its own centre).</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>A 2-D PCA picture can show real structure even when it keeps
only a fraction of the variance; the share tells you how much is hidden.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of the 40 words' variation do the two plotted directions hold, in "
                                    "percent?",
             "answer": "About 33%.", "why": "pca.py: 0.335.",
             "key": {"parts": [{"label": None, "value": 33, "tol": 1, "unit": "%"}]}},
            {"kind": "short", "q": "Why might a 2-D PCA plot of word embeddings mislead you?",
             "answer": "It hides most of the variation (two-thirds here); words that look close in 2-D can be far apart "
                       "in the remaining directions.", "why": "Projection only drops information."},
        ],
    },
    {
        "title": "Variance is not meaning",
        "segment": (71, 111),
        "figures": [{"t": 87.5, "caption": "Layer-6 activations: the first token of every window is 35× longer, and "
                                           "the first component (90% of the variance) just points at it."},
                    {"t": 100.5, "caption": "Without first positions: PC1 6%, top 10 30%; line breaks at one end, "
                                            "content words at the other."}],
        "body": [
            """<p>Collect GPT-2's residual-stream vectors after layer 6 for 3,584 tokens of Shakespeare (windows of 256).
PCA says the first direction holds 89.6% of the variance. But the first token of each window has an average length of
3,053, against 87 for every other token (models park huge values on the first position, often called an attention
sink), and those 14 vectors dominate the covariance.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Dropping position 0, the first direction holds 6.3% and the top ten 30.0%, and the top direction now
means something: line breaks sit at one end, content words such as "senators", "misery" and "malice" at the other.</p>""",
            """<div class="box key"><b class="t">Key idea</b>PCA maximises variance, so a few huge outliers can own the
top components. Check what the directions separate before trusting them.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The first token's activations average 3,053 in length, the rest 87. About how many "
                                    "times longer is it?",
             "answer": "About 35.", "why": "3,053 / 87 = 35.1.",
             "key": {"parts": [{"label": None, "value": 35, "tol": 0.5, "unit": None}]}},
            {"kind": "number", "q": "Without position 0, what share of the variance do the top 10 directions hold, in "
                                    "percent?",
             "answer": "30%.", "why": "pca.py: 0.300.",
             "key": {"parts": [{"label": None, "value": 30, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“The direction of largest variance is always the most meaningful one.”",
             "answer": "False.", "why": "Here it was a handful of outlier vectors.", "key": {"value": False}},
        ],
    },
    {
        "title": "PCA in code",
        "segment": (111, 131),
        "figures": [{"t": 119.0, "caption": "Centre, SVD, project, shares: PCA in four lines."}],
        "body": [
            """<p>Centre with the mean, take the SVD, project onto the first rows of Vᵀ for the coordinates, and divide
the squared singular values by their sum for each direction's share of the variance.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> PCA of a data matrix <code>X</code> (rows = points).",
             "code": """Xc = X - X.mean(0)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
coords = Xc @ Vt[:2].T
share = s**2 / (s**2).sum()""",
             "answer": "coords are the 2-D positions; share[0] is the first direction's share (0.913 for the 2-D cloud).",
             "why": "Each row of Vt is a principal direction."},
        ],
    },
]
