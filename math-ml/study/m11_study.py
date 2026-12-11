"""Study guide content for Math for Machine Learning, Properly, episode 11: Expectation and Variance.

Build:  python framework/study_guide.py math-ml m11 --video math-ml/media/videos/m11_scene/1080p60/VarianceVideo.mp4
Every number comes from code/m11_expectation_variance/init.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 11",
    "title": "Expectation and Variance",
    "tagline": "Two rules about averages, and why weights start at 1/√n",
    "duration": "2:06",
    "intro": """<p>Two rules: expectations always add, and for independent variables variances add too. A neuron sums n
products, so its output's variance grows like n, and its spread like √n, unless the weights are scaled by 1/√n.
Through 20 layers, small errors in that scale compound: the signal fades to 1% or grows 87-fold. ReLU halves the
variance, which is why He initialisation multiplies by √2.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> the Foundations episode on probability. Code:
<code>code/m11_expectation_variance</code> (NumPy and PyTorch; seconds on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Expectation adds",
        "segment": (8, 28),
        "figures": [{"t": 27.5, "caption": "One die averages 3.5; the sum of 10 dice averages 35."}],
        "body": [
            """<p>The <b>expectation</b> E[X] is the probability-weighted average of X's values: the long-run average.
One die: (1 + 2 + … + 6)/6 = 3.5. <b>Linearity</b>: E[aX + bY] = a E[X] + b E[Y] for any X and Y, independent or not. So
the sum of 10 dice averages 10 × 3.5 = 35.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Expectations add, always.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the expected sum of 4 dice?",
             "answer": "14.", "why": "4 × 3.5.",
             "key": {"parts": [{"label": None, "value": 14, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“E[X + Y] = E[X] + E[Y] only holds if X and Y are independent.”",
             "answer": "False.", "why": "Linearity of expectation needs no independence.", "key": {"value": False}},
        ],
    },
    {
        "title": "Variance adds, for independent variables",
        "segment": (28, 47),
        "figures": [{"t": 46.0, "caption": "One die: variance 2.92. Sum of 10: 29.2 (simulated 29.16). Average of 10: "
                                           "0.292."}],
        "body": [
            """<p><b>Variance</b> is the average squared distance from the mean: Var[X] = E[(X − E[X])²]; its square root
is the standard deviation, the spread. One die: ((2.5)² + (1.5)² + (0.5)² + …)/6 = 35/12 = 2.917. For
<b>independent</b> X and Y, Var[X + Y] = Var[X] + Var[Y], so the sum of 10 dice has variance 29.17 (a simulation of
200,000 throws gave 29.16).</p>""",
            '{fig0}',
            """<p>Scaling multiplies variance by the square: Var[cX] = c² Var[X]. So the <i>average</i> of 10 dice has
variance 29.17 / 10² = 0.292: averaging n independent things divides the variance by n and the spread by √n.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Independent variances add; scaling by c multiplies variance
by c².</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the variance of one die? (three decimals)",
             "answer": "2.917.", "why": "35/12.",
             "key": {"parts": [{"label": None, "value": 2.917, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "X has variance 4. What is the variance of 3X?",
             "answer": "36.", "why": "3² × 4.",
             "key": {"parts": [{"label": None, "value": 36, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "What is the variance of the average of 100 dice? (four decimals)",
             "answer": "0.0292.", "why": "2.917 / 100.",
             "key": {"parts": [{"label": None, "value": 0.0292, "tol": 0.0001, "unit": None}]}},
        ],
    },
    {
        "title": "Why 1/√n",
        "segment": (47, 95),
        "figures": [{"t": 64.0, "caption": "768 terms of variance 1: spread 27.7. Weights × 1/√n: spread 1.00."},
                    {"t": 80.0, "caption": "20 linear layers: scale 1/√n keeps the size at 1.00; 0.8/√n fades to 0.012; "
                                           "1.25/√n grows to 87."},
                    {"t": 94.5, "caption": "ReLU halves the variance: 1/√n leaves 0.0013 after 20 layers; He (√2/√n) "
                                           "stays near 1."}],
        "body": [
            """<p>A neuron computes w·x = Σ w<sub>i</sub>x<sub>i</sub>. With independent w<sub>i</sub>, x<sub>i</sub>
of mean 0 and variance 1, each product has variance 1 and the n = 768 terms add to variance 768: spread √768 = 27.7
(measured 27.66). Drawing the weights with standard deviation 1/√n makes each term's variance 1/n, and the sum's
variance 1 (measured spread 0.998).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Through layers, the factors multiply. With weights of spread s/√n, each linear layer multiplies the
signal's size by about s: after 20 layers, 0.8²⁰ ≈ 0.0115 (measured 0.0116) and 1.25²⁰ ≈ 87 (measured 86.9). A ReLU
sets the negative half to zero, halving the mean square, so with 1/√n each ReLU layer multiplies the size by 1/√2:
after 20 layers, 2⁻¹⁰ ≈ 0.001 (measured 0.0013). <b>He initialisation</b> uses √2/√n to compensate (measured 1.32 after
20 layers).</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Choose the weight scale so each layer keeps the variance
at 1: 1/√n for linear layers, √(2/n) for ReLU.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A neuron has n = 400 inputs with weights and inputs of variance 1. What is the "
                                    "spread (standard deviation) of w·x?",
             "answer": "20.", "why": "√400.",
             "key": {"parts": [{"label": None, "value": 20, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "He initialisation for n = 512: what weight standard deviation? (four decimals)",
             "answer": "0.0625.", "why": "√(2/512) = √(1/256) = 1/16.",
             "key": {"parts": [{"label": None, "value": 0.0625, "tol": 0.0001, "unit": None}]}},
            {"kind": "number", "q": "Each layer multiplies the signal size by 0.8. What is it after 20 layers? (three "
                                    "decimals)",
             "answer": "About 0.012.", "why": "0.8²⁰ = 0.0115.",
             "key": {"parts": [{"label": None, "value": 0.012, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Defaults, biases and normalisation",
        "segment": (95, 126),
        "figures": [{"t": 109.5, "caption": "PyTorch's default Linear (std 1/√(3n)) through 20 ReLU layers: the input's "
                                            "signal falls to 2e-8; with biases the output is 0.015, almost all bias."},
                    {"t": 115.5, "caption": "He initialisation in code."}],
        "body": [
            """<p>PyTorch's default <code>nn.Linear</code> draws weights uniformly in ±1/√n: standard deviation
1/√(3n) = 0.0208 for n = 768, well below He's 0.0510. Through 20 ReLU layers the part of the output that depends on the
input shrinks to 1.5×10⁻⁸ of its size, while the default biases keep the output at about 0.015: what comes out is
almost all bias. Real networks avoid this with matched initialisation, residual connections and
<b>normalisation layers</b> (LayerNorm, BatchNorm), which reset the scale at every layer.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
        ],
        "exercises": [
            {"kind": "number", "q": "A uniform distribution on [−a, a] has variance a²/3. With a = 1/√n and n = 768, "
                                    "what is the standard deviation? (four decimals)",
             "answer": "0.0208.", "why": "√(1/(3·768)).",
             "key": {"parts": [{"label": None, "value": 0.0208, "tol": 0.0001, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Push a signal through 20 ReLU layers and watch its size.",
             "code": """x = torch.randn(512, 768)
for _ in range(20):
    W = torch.randn(768, 768) * (2 / 768) ** 0.5
    x = torch.relu(x @ W)
print(x.pow(2).mean().sqrt())""",
             "answer": "About 1 (init.py: 1.32); with (1 / 768) ** 0.5 instead, about 0.001.",
             "why": "√2 compensates for ReLU halving the variance."},
        ],
    },
]
