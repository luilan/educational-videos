"""Study guide content for Math for Machine Learning, Properly, episode 13: Bayes' Rule.

Build:  python framework/study_guide.py math-ml m13 --video math-ml/media/videos/m13_scene/1080p60/BayesVideo.mp4
Every number comes from code/m13_bayes/bayes.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 13",
    "title": "Bayes' Rule",
    "tagline": "Priors, posteriors, and why weight decay is a prior",
    "duration": "2:20",
    "intro": """<p><b>Bayes' rule</b> combines what you believed before the data (the <b>prior</b>) with how well each
possibility explains the data (the <b>likelihood</b>) into the <b>posterior</b>. The most probable value under the
posterior, the <b>MAP</b> estimate, fixes maximum likelihood's overconfidence: a prior on character pairs gives
smoothing, and a Gaussian prior on a model's weights gives exactly weight decay.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 12 (Maximum Likelihood). Code:
<code>code/m13_bayes</code> (NumPy and transformers; about a minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Prior × likelihood → posterior",
        "segment": (8, 50),
        "figures": [{"t": 30.5, "caption": "posterior ∝ prior × likelihood."},
                    {"t": 49.5, "caption": "3 heads in 3: maximum likelihood says p = 1; with a Beta(2, 2) prior the "
                                           "posterior Beta(5, 2) peaks at 0.8."}],
        "body": [
            """<p>Bayes' rule: P(θ | data) = P(data | θ) P(θ) / P(data). The denominator doesn't depend on θ, so the
<b>posterior</b> is proportional to <b>likelihood × prior</b>. The <b>MAP</b> (maximum a posteriori) estimate is the θ
where the posterior is highest.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>A coin lands heads 3 times in 3. Maximum likelihood gives p = 1: tails would be impossible. A Beta(a, b)
prior has density ∝ p<sup>a−1</sup>(1 − p)<sup>b−1</sup>; with h heads and t tails the posterior is
Beta(a + h, b + t). Starting from Beta(2, 2) ("roughly fair"), the posterior is Beta(5, 2): MAP (5 − 1)/(5 + 2 − 2) =
0.8, posterior mean 5/7 = 0.714. The prior acts like a few imagined extra throws.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Posterior ∝ prior × likelihood; a prior is extra,
imagined data.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Prior Beta(2, 2), data 3 heads and 0 tails. What is the MAP estimate of p?",
             "answer": "0.8.", "why": "(a + h − 1)/(a + b + h + t − 2) = 4/5.",
             "key": {"parts": [{"label": None, "value": 0.8, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "Prior Beta(1, 1) (uniform), data 7 heads and 3 tails. What is the MAP estimate?",
             "answer": "0.7.", "why": "A uniform prior leaves the maximum where the likelihood's is: 7/10.",
             "key": {"parts": [{"label": None, "value": 0.7, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Smoothing is a prior",
        "segment": (50, 70),
        "figures": [{"t": 69.0, "caption": "Held-out loss of the Shakespeare bigram model vs the prior strength α: "
                                           "best around 0.5–1 (2.482)."}],
        "body": [
            """<p>For the bigram model, a Dirichlet(α) prior on each row of probabilities gives the posterior mean
P(b | a) = (count(ab) + α) / (count(a) + Vα): <b>add-α smoothing</b>, and no pair gets probability zero. Held-out loss
on Tiny Shakespeare: 2.4913 at α = 0.001, 2.4838 at 0.1, 2.4819 at 1, 2.4877 at 5. Too weak a prior overfits rare
pairs; too strong a prior pulls everything towards uniform.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Add-α smoothing = posterior mean under a Dirichlet prior;
choose α on held-out data.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With α = 0.5 and V = 65, a character seen 935 times followed by a pair never seen: "
                                    "what probability? (five decimals)",
             "answer": "0.00052.", "why": "0.5 / (935 + 32.5) = 0.000517.",
             "key": {"parts": [{"label": None, "value": 0.00052, "tol": 0.00001, "unit": None}]}},
            {"kind": "mc", "q": "As α grows very large, add-α probabilities approach…",
             "options": ["The counts", "The uniform distribution 1/V", "Zero", "One"],
             "answer": "B.", "why": "(count + α)/(n + Vα) → 1/V.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "A Gaussian prior is weight decay",
        "segment": (70, 123),
        "figures": [{"t": 86.0, "caption": "A bell-curve prior on each weight: log prior = −w²/2σ², so MAP = loss + "
                                           "λ|w|²: weight decay."},
                    {"t": 111.0, "caption": "1,000 examples, 768 weights: no prior gives test error 8.19 (guessing the "
                                            "average: 8.87); λ = 0.01 gives 3.65."},
                    {"t": 122.5, "caption": "Too strong (λ = 1): 8.19 again. Gradient descent with weight decay equals "
                                            "the Bayes formula to 6e-15."}],
        "body": [
            """<p>Put an independent Gaussian prior N(0, σ²) on every weight. Its log is −|w|²/(2σ²) + const, so
maximising the log posterior means minimising <b>loss + λ|w|²</b>, with λ set by σ and the noise level. That is
<b>L2 regularisation</b>, which gradient descent implements as <b>weight decay</b>: w ← w − lr(∇loss + λw). For least
squares the MAP weights have a closed form, ridge regression: w = (XᵀX/n + λI)⁻¹ Xᵀy/n.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Predicting a GPT-2 token's length from its 768-number embedding with only 1,000 training examples:
without a prior, the training error is 0.29 but the test error is 8.19, barely better than always guessing the average
(8.87). With λ = 0.01 the test error falls to 3.65 and the weights' size shrinks from 378 to 9. Too strong a prior
(λ = 1) gives 8.19 again. Gradient descent with weight decay 0.01 converges to the closed-form weights to
6×10⁻¹⁵.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Weight decay = MAP with a Gaussian prior; it matters most
when data is scarce compared with the number of weights.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Which λ gave the lowest test error in bayes.py?",
             "answer": "0.01.", "why": "Test MSE 3.65.",
             "key": {"parts": [{"label": None, "value": 0.01, "tol": 0.0001, "unit": None}]}},
            {"kind": "tf", "q": "“Adding λ|w|² to the loss is the same as gradient descent with weight decay λ (for "
                                "plain gradient descent).”",
             "answer": "True.", "why": "The gradient of (λ/2)|w|² is λw, the decay term (with λ|w|² it is 2λw: the same "
                                       "thing up to how λ is defined).", "key": {"value": True}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Ridge regression in closed form and by gradient descent.",
             "code": """w = np.linalg.solve(X.T @ X / n + lam * np.eye(d), X.T @ y / n)
for _ in range(20000):
    w2 -= lr * (X.T @ (X @ w2 - y) / n + lam * w2)""",
             "answer": "bayes.py: the two agree to 6e-15 for λ = 0.01.",
             "why": "Both minimise ½‖Xw − y‖²/n + (λ/2)|w|²."},
        ],
    },
]
