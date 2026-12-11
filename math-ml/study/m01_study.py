"""Study guide content for Math for Machine Learning, Properly, episode 1: Bases and Dimension.

Build:  python framework/study_guide.py math-ml m01 --video math-ml/media/videos/m01_scene/1080p60/BasesVideo.mp4
Every number comes from code/m01_bases_and_dimension/bases.py (results.json; GPT-2 small's token embeddings) or from
the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 1",
    "title": "Bases and Dimension",
    "tagline": "How many directions does a model really use?",
    "duration": "2:26",
    "intro": """<p>This lesson answers one question: GPT-2 gives every token 768 numbers, but does it really use 768
independent directions? To answer it we define <b>span</b>, <b>basis</b>, <b>dimension</b> and <b>rank</b>, measure
rank with singular values, and apply it to GPT-2's 50,257 token embeddings: all 768 directions are used (rank 768), but
very unevenly. 90% of the variation sits in 558 directions, against 674 for random vectors, and every token shares a
common offset.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> Foundations episodes on vectors and matrices.
Code: <code>code/m01_bases_and_dimension</code> (NumPy, PyTorch and transformers; GPT-2 small is downloaded once,
about 500 MB; runs in about a minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Span, basis, dimension, rank",
        "segment": (8, 53),
        "figures": [{"t": 36.5, "caption": "a = (1, 0, 1), b = (0, 1, 1) and c = a + b: all three only reach a plane."},
                    {"t": 53.0, "caption": "Span, basis, dimension and rank: here the rank is 2."}],
        "body": [
            """<p>The <b>span</b> of some vectors is everything you can reach by adding and scaling them. A <b>basis</b> of
that span is a set of independent vectors (none is a combination of the others) that still spans it; the number of
vectors in any basis is the <b>dimension</b>. The <b>rank</b> of a set of vectors (or of the matrix whose rows they
are) is the dimension of their span.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Example: a = (1, 0, 1), b = (0, 1, 1), c = (1, 1, 2). Since c = a + b, c adds nothing new: the three
vectors span a plane, the dimension is 2 and the rank is 2, even though each vector has 3 numbers.</p>""",
            """<div class="box key"><b class="t">Key idea</b>How many numbers a vector has is not how many independent
directions a set of vectors uses: that is the rank.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the rank of the vectors (1, 0, 1), (0, 1, 1) and (1, 1, 2)?",
             "answer": "2.", "why": "The third is the sum of the first two; the first two are independent.",
             "key": {"parts": [{"label": None, "value": 2, "tol": 0.5, "unit": None}]}},
            {"kind": "tf", "q": "“Ten vectors of 768 numbers each always span 768 dimensions.”",
             "answer": "False.", "why": "Ten vectors can span at most 10 dimensions.", "key": {"value": False}},
            {"kind": "number", "q": "What is the largest possible rank of 50,257 vectors with 768 numbers each?",
             "answer": "768.", "why": "Rank can't exceed the number of coordinates (or the number of vectors).",
             "key": {"parts": [{"label": None, "value": 768, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "Measuring rank with singular values",
        "segment": (54, 84),
        "figures": [{"t": 70.0, "caption": "Singular values of the three vectors: 3, 1, 0. The zero is the missing "
                                           "direction."},
                    {"t": 83.5, "caption": "GPT-2's embedding matrix: 50,257 × 768, rank 768."}],
        "body": [
            """<p>The <b>singular value decomposition</b> (episode 4) gives one non-negative number per direction, the
<b>singular values</b>, telling how much the vectors use that direction. The rank is the number of singular values that
are not zero (in practice: not tiny compared with the largest). For our three vectors they are 3, 1 and 0, so the rank
is 2.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>GPT-2's token embedding matrix has 50,257 rows (one per token) and 768 columns. All 768 singular values
are clearly above zero: <b>rank 768</b>. No direction is wasted.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Rank = the number of non-zero singular values.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A matrix has singular values 9, 4, 0.5, 0 and 0. What is its rank?",
             "answer": "3.", "why": "Three singular values are non-zero.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.5, "unit": None}]}},
            {"kind": "mc", "q": "What does a singular value of 0 mean?",
             "options": ["The vectors are all zero", "One direction is not used at all",
                         "The matrix has an error", "The vectors are orthogonal"],
             "answer": "B.", "why": "Each singular value measures how much one direction is used.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Used, but unevenly",
        "segment": (84, 115),
        "figures": [{"t": 103.0, "caption": "Share of the variation in the first k directions: GPT-2 needs 558 for 90% "
                                            "and 712 for 99%; random vectors need 674 and 759."},
                    {"t": 114.5, "caption": "The average embedding is 0.52 times as long as a typical one: a shared offset "
                                            "(illustration)."}],
        "body": [
            """<p>Squared singular values measure how much of the total variation each direction carries (after removing
the average vector). Sorting them and adding them up shows how many directions it takes to hold a given share:</p>""",
            """<table><tr><th>share of the variation</th><th>50%</th><th>90%</th><th>99%</th></tr>
<tr><td>GPT-2 embeddings</td><td>182</td><td>558</td><td>712</td></tr>
<tr><td>random vectors, same shape</td><td>344</td><td>674</td><td>759</td></tr></table>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>A single number for this unevenness is the <b>participation ratio</b> (Σs²)² / Σs⁴, an "effective
dimension": 428 for GPT-2 against 756 for random vectors. GPT-2 also has a shared offset: the average of all embeddings
is 0.52 times as long as a typical embedding, so all tokens point partly the same way.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Full rank does not mean equal use: a few directions carry
much more variation than others.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many directions hold 90% of the variation of GPT-2's embeddings?",
             "answer": "558.", "why": "Read from the cumulative curve.",
             "key": {"parts": [{"label": None, "value": 558, "tol": 0.5, "unit": None}]}},
            {"kind": "number", "q": "Singular values 3, 1, 0: what share of the variation is in the first direction, in "
                                    "percent?",
             "answer": "90%.", "why": "Squares: 9, 1, 0; 9 / 10 = 0.9.",
             "key": {"parts": [{"label": None, "value": 90, "tol": 0.5, "unit": "%"}]}},
            {"kind": "short", "q": "Why do random vectors need more directions than GPT-2's embeddings to reach 90%?",
             "answer": "Random vectors spread their variation almost evenly over all directions; learned embeddings "
                       "concentrate it in some directions.", "why": "Training shapes which directions matter."},
        ],
    },
    {
        "title": "Why rank matters, in code",
        "segment": (115, 136),
        "figures": [{"t": 128.0, "caption": "Rank decides what a layer can tell apart; the idea returns in attention "
                                            "heads, low-rank fine-tuning and PCA."},
                    {"t": 135.0, "caption": "Counting directions in code: singular values, squared, accumulated."}],
        "body": [
            """<p>A matrix of rank r squashes every input onto at most r directions, so inputs that differ only in the
other directions become indistinguishable. Low rank comes back throughout the course: each attention head compares
words through a rank-64 matrix (episode 2), LoRA fine-tunes with low-rank updates (episode 4), and PCA keeps the few
directions with the most variation (episode 5).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Rank limits what can be told apart; low-rank structure is
everywhere in models.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Count the directions holding 90% of the variation of a matrix "
                                  "<code>X</code> (rows = vectors).",
             "code": """s = np.linalg.svd(X - X.mean(0), compute_uv=False)
share = np.cumsum(s**2) / (s**2).sum()
need_90 = np.searchsorted(share, 0.90) + 1""",
             "answer": "bases.py does exactly this for GPT-2's embeddings: 558.",
             "why": "searchsorted finds the first position where the running share reaches 90%."},
        ],
    },
]
