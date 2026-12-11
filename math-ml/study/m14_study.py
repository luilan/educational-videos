"""Study guide content for Math for Machine Learning, Properly, episode 14: High Dimensions.

Build:  python framework/study_guide.py math-ml m14 --video math-ml/media/videos/m14_scene/1080p60/HighDimVideo.mp4
Every number comes from code/m14_high_dimensions/hd.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 14",
    "title": "High Dimensions",
    "tagline": "Why almost everything is at right angles",
    "duration": "2:13",
    "intro": """<p>Intuition from two and three dimensions fails in the hundreds of dimensions models work in. Random
directions are almost always nearly perpendicular (cosines spread only about 1/√d), random vectors all have about the
same length, and tens of thousands of directions can be nearly perpendicular to each other in 768 dimensions. That
last fact lets models store more features than they have dimensions: <b>superposition</b>.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 (Bases and Dimension) and 11 (Expectation and
Variance). Code: <code>code/m14_high_dimensions</code> (NumPy, PyTorch, transformers; a minute or two on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Random directions are nearly perpendicular",
        "segment": (8, 39),
        "figures": [{"t": 38.0, "caption": "Cosine between random directions: spread 0.71 in 2-D, 0.036 in 768-D, where "
                                           "99.5% of pairs have |cos| < 0.1."}],
        "body": [
            """<p>The cosine of two vectors is their dot product divided by both lengths. For random Gaussian directions
in d dimensions it is a sum of d small independent terms, so (episode 11) its mean is 0 and its spread is about
<b>1/√d</b>. Measured: 0.705 in 2-D, 0.100 in 100-D, 0.0360 in 768-D. In 768 dimensions 99.5% of random pairs have
|cos| &lt; 0.1, an angle between 84° and 96°.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>In high dimensions, two random directions are almost
always nearly perpendicular: cosine ≈ 0 ± 1/√d.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "About what is the spread of the cosine between random directions in d = 10,000? "
                                    "(three decimals)",
             "answer": "0.010.", "why": "1/√10,000.",
             "key": {"parts": [{"label": None, "value": 0.01, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "cos θ = 0.1. What is θ in degrees? (one decimal)",
             "answer": "84.3.", "why": "arccos 0.1.",
             "key": {"parts": [{"label": None, "value": 84.3, "tol": 0.1, "unit": "°"}]}},
        ],
    },
    {
        "title": "Lengths concentrate",
        "segment": (39, 56),
        "figures": [{"t": 55.5, "caption": "Length/√d: 0.89 ± 0.46 in 2-D, 0.999 ± 0.026 in 768-D; 99.96% of a 768-D "
                                           "ball's volume is in its outer 1% shell."}],
        "body": [
            """<p>A random Gaussian vector's squared length is a sum of d independent squares of mean 1, so it averages d
and spreads only about √(2d): the length divided by √d is 0.888 ± 0.464 in 2-D but 0.999 ± 0.026 in 768-D. All random
vectors have nearly the same length. Similarly, the volume of a ball within 99% of its radius is 0.99<sup>d</sup> of the
total, so the outer 1% shell holds 1 − 0.99<sup>768</sup> = 99.96% of a 768-dimensional ball.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>In high dimensions, almost everything sits at the same
distance: near the surface.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of a 100-dimensional ball's volume lies in its outer 1% shell, in "
                                    "percent? (one decimal)",
             "answer": "63.4%.", "why": "1 − 0.99¹⁰⁰.",
             "key": {"parts": [{"label": None, "value": 63.4, "tol": 0.1, "unit": "%"}]}},
            {"kind": "tf", "q": "“In 768 dimensions, a random Gaussian vector's length is usually close to √768.”",
             "answer": "True.", "why": "hd.py: length/√d = 0.999 ± 0.026.", "key": {"value": True}},
        ],
    },
    {
        "title": "GPT-2's embeddings",
        "segment": (56, 92),
        "figures": [{"t": 77.0, "caption": "Random token pairs: raw cosine 0.27 (shared offset); with the average removed, "
                                           "0.00 ± 0.049."},
                    {"t": 91.5, "caption": "The exceptions carry meaning: Monday·Tuesday 0.86, king·queen 0.57, cat·dog "
                                           "0.49, cat·Tuesday 0.06."}],
        "body": [
            """<p>Random pairs of GPT-2 token embeddings have cosine 0.268 on average: every embedding shares an offset
(episode 1). After removing the average vector the cosines centre on 0.000 with spread 0.049, a little wider than
random 768-d vectors (0.036). So most tokens are nearly perpendicular to each other, like random directions.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Meaning shows up as large exceptions: Monday·Tuesday 0.864, king·queen 0.569, cat·dog 0.489, against
cat·Tuesday 0.059. With a background spread of 0.05, a cosine of 0.5 is about ten spreads away: an unmistakable
signal.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Unrelated tokens are nearly perpendicular; related ones
stand out far above the 1/√d background.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The background spread of centred GPT-2 cosines is 0.049. How many spreads above zero "
                                    "is king·queen (0.569)? (nearest whole number)",
             "answer": "About 12.", "why": "0.569 / 0.049 = 11.6.",
             "key": {"parts": [{"label": None, "value": 12, "tol": 0.5, "unit": None}]}},
            {"kind": "short", "q": "Why are raw GPT-2 cosines positive on average?",
             "answer": "All embeddings share a common offset (the average vector), which adds a positive component to "
                       "every dot product.", "why": "Removing the average centres them at 0."},
        ],
    },
    {
        "title": "Packing and superposition",
        "segment": (92, 133),
        "figures": [{"t": 103.5, "caption": "50,257 random directions in 768-D: every pair at least 77.5° apart."},
                    {"t": 115.5, "caption": "More features than dimensions, each on an almost perpendicular direction: "
                                            "superposition."}],
        "body": [
            """<p>Only 768 directions can be exactly perpendicular in 768 dimensions. But nearly perpendicular is much
cheaper: 50,257 random unit directions (as many as GPT-2 has tokens) still have every pair at least 77.5° apart, largest
|cos| 0.216; even 768 random ones already reach 0.162. The number of directions with small pairwise overlaps grows
exponentially with the dimension.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>This is why a model can represent far more <b>features</b> than it has dimensions: each feature gets
its own almost perpendicular direction, and reading one feature picks up only small interference from the others
(<b>superposition</b>, studied in the Interpretability series). Sparse use helps: when only a few features are active
at once, the small overlaps rarely add up.</p>""",
            """<div class="box key"><b class="t">Key idea</b>d dimensions hold d exactly perpendicular directions but
vastly more nearly perpendicular ones.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Among 50,257 random directions in 768-D, what was the smallest angle between any two "
                                    "(degrees, one decimal)?",
             "answer": "77.5.", "why": "hd.py: largest |cos| 0.216.",
             "key": {"parts": [{"label": None, "value": 77.5, "tol": 0.1, "unit": "°"}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Cosine of every pair of rows of E.",
             "code": """U = E / np.linalg.norm(E, axis=1, keepdims=True)
cos = U @ U.T
np.fill_diagonal(cos, 0)
print(np.abs(cos).max())""",
             "answer": "For random rows in 768-D this is about 0.16–0.22 depending on the number of rows.",
             "why": "Unit rows make every dot product a cosine."},
        ],
    },
]
