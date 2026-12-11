"""Study guide content for Math for Machine Learning, Properly, episode 7: Gradient Descent, Properly.

Build:  python framework/study_guide.py math-ml m07 --video math-ml/media/videos/m07_scene/1080p60/GDVideo.mp4
Every number comes from code/m07_gradient_descent/gd.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 7",
    "title": "Gradient Descent, Properly",
    "tagline": "Why the step size and the curvature decide everything",
    "duration": "2:14",
    "intro": """<p>Gradient descent repeats x ← x − lr·∇f(x). On a quadratic, each direction of curvature λ is multiplied
by (1 − lr·λ) every step, which gives two exact rules: the step is stable only if lr &lt; 2/λ<sub>max</sub>, and the
speed is limited by the <b>condition number</b> κ = λ<sub>max</sub>/λ<sub>min</sub>. We check both on toy bowls and
on a real least-squares fit to GPT-2's embeddings, where 1% over the limit makes the loss explode.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3 (Eigenvectors) and 6 (Derivatives as
Linear Maps). Code: <code>code/m07_gradient_descent</code> (NumPy and transformers for GPT-2's embeddings; about a
minute on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "One dimension: the factor (1 − lr·λ)",
        "segment": (8, 40),
        "figures": [{"t": 39.0, "caption": "f = ½x²: lr 0.5 halves x, 1 lands at once, 1.9 flips but shrinks, 2.1 flips "
                                           "and grows."}],
        "body": [
            """<p>For f(x) = (λ/2)x² the gradient is λx, so a step gives x ← x − lr·λx = (1 − lr·λ)x. Everything depends
on that factor. With λ = 1: lr 0.5 gives ×0.5 each step; lr 1 gives ×0, the minimum in one step; lr 1.9 gives ×(−0.9),
overshooting to the other side but shrinking; lr 2.1 gives ×(−1.1), flipping and growing without limit.</p>""",
            '{fig0}',
            """<p>The iterates shrink exactly when |1 − lr·λ| &lt; 1, that is <b>0 &lt; lr &lt; 2/λ</b>. Curvature λ is the
second derivative, so steeper bowls allow only smaller steps.</p>""",
            """<div class="box key"><b class="t">Key idea</b>On a quadratic, gradient descent is stable exactly when
lr &lt; 2 / curvature.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "f(x) = ½x², lr = 1.9, x₀ = 1. What is x₁?",
             "answer": "−0.9.", "why": "(1 − 1.9)·1.",
             "key": {"parts": [{"label": None, "value": -0.9, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "A parabola has curvature λ = 4. What is the largest stable learning rate?",
             "answer": "0.5.", "why": "2/λ = 2/4.",
             "key": {"parts": [{"label": None, "value": 0.5, "tol": 0.001, "unit": None}]}},
            {"kind": "tf", "q": "“With lr = 2/λ exactly, gradient descent on (λ/2)x² converges.”",
             "answer": "False.", "why": "The factor is −1: x flips sign forever without shrinking.", "key": {"value": False}},
        ],
    },
    {
        "title": "The condition number",
        "segment": (40, 81),
        "figures": [{"t": 53.0, "caption": "A bowl ten times flatter one way: the best step zigzags across the steep "
                                           "direction and crawls along the flat one."},
                    {"t": 67.0, "caption": "Steps to cut the loss a million-fold with the best fixed step: 1, 35 and "
                                           "346 for condition numbers 1, 10 and 100."},
                    {"t": 81.0, "caption": "Condition 10: steps vs learning rate; nothing converges from lr = 2 on."}],
        "body": [
            """<p>In several dimensions, the Hessian's eigenvectors are independent directions, each with its own factor
(1 − lr·λ<sub>i</sub>). The step must satisfy lr &lt; 2/λ<sub>max</sub> for the steepest one, and then the flattest
direction shrinks only by (1 − lr·λ<sub>min</sub>) per step. The best fixed step, 2/(λ<sub>max</sub> + λ<sub>min</sub>),
balances the two and multiplies the error by (κ − 1)/(κ + 1) per step, where κ = λ<sub>max</sub>/λ<sub>min</sub> is the
<b>condition number</b>.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Measured on bowls with curvatures 1 and 1/κ: cutting the loss a million-fold takes 1 step for κ = 1,
35 for κ = 10 and 346 for κ = 100. Sweeping the step size on the κ = 10 bowl: 569 steps at lr 0.1, 55 at 1.0, 31 at
1.7, then slower again near the limit (66 at 1.9) and no convergence from 2.0 on.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>The steepest direction caps the step; the flattest sets the
speed. Steps needed grow roughly in proportion to κ.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Curvatures 1 and 0.1. What is the condition number?",
             "answer": "10.", "why": "λmax / λmin = 1 / 0.1.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "With κ = 10, by what factor does the best fixed step shrink the error each step? "
                                    "(three decimals)",
             "answer": "0.818.", "why": "(κ − 1)/(κ + 1) = 9/11.",
             "key": {"parts": [{"label": None, "value": 0.818, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "Curvatures 1 and 0.1: what is the best fixed step 2/(λmax + λmin)? (three decimals)",
             "answer": "1.818.", "why": "2 / 1.1.",
             "key": {"parts": [{"label": None, "value": 1.818, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "A real problem at the limit",
        "segment": (81, 118),
        "figures": [{"t": 101.5, "caption": "Least squares on GPT-2's embeddings: curvature XᵀX/n, top eigenvalue 5.29, "
                                            "largest stable step 0.378."},
                    {"t": 117.0, "caption": "0.99 × the limit: loss 24.4 → 1.17 in 1000 steps; 1.01 × the limit: "
                                            "explodes."}],
        "body": [
            """<p>Predict each of GPT-2's 50,257 tokens' length in characters from its 768-number embedding (plus a bias)
with least squares, L(w) = ‖Xw − y‖²/(2n). Its Hessian is the constant matrix <b>XᵀX/n</b>. Its top eigenvalue is
5.293, so the largest stable step is 2/5.293 = 0.378.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>At 0.99 times that step, the loss falls from 24.43 (predicting zero) to 1.174 in 1000 steps; the best
possible is 1.107. At 1.01 times, it reaches 1,052 after 100 steps and keeps growing. The smallest eigenvalue is
1.55×10⁻⁷, a condition number of 34 million, so the last part of the descent would take millions of steps. Directions
that flat barely change the loss, which is why 1000 steps already get close.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The theory is exact on quadratics: 1% over 2/λmax diverges,
1% under converges.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "λmax = 5.293. What is the largest stable learning rate? (three decimals)",
             "answer": "0.378.", "why": "2 / 5.293.",
             "key": {"parts": [{"label": None, "value": 0.378, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "With λmax = 5.293, λmin = 1.55e-7, about how many millions is the condition number?",
             "answer": "About 34.", "why": "5.293 / 1.55e-7 = 3.4 × 10⁷.",
             "key": {"parts": [{"label": None, "value": 34, "tol": 1, "unit": None}]}},
            {"kind": "short", "q": "Why does the run at 0.99 × the limit converge more slowly at first than the one at "
                                   "0.5 × the limit?",
             "answer": "Its factor along the steepest direction is 1 − 1.98 = −0.98, so that component flips sign and "
                       "shrinks only 2% per step, while at 0.5× it is multiplied by 0.",
             "why": "Near the limit the steep direction oscillates."},
        ],
    },
    {
        "title": "In code",
        "segment": (118, 134),
        "figures": [{"t": 124.5, "caption": "Curvature matrix, its largest eigenvalue, a step just inside 2/λmax."}],
        "body": [
            """<p>For least squares the curvature matrix is exact and constant, so the safe step can be computed before
training. For neural networks the Hessian changes as training goes; episode 9 measures its top eigenvalue with
Hessian-vector products.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Find the largest stable step for least squares and train "
                                  "just inside it.",
             "code": """H = X.T @ X / n
lmax = np.linalg.eigvalsh(H)[-1]
lr = 0.99 * 2 / lmax
for step in range(1000):
    w -= lr * X.T @ (X @ w - y) / n""",
             "answer": "gd.py: lmax 5.293, loss 1.174 after 1000 steps; change 0.99 to 1.01 and it diverges.",
             "why": "The gradient of ‖Xw − y‖²/(2n) is Xᵀ(Xw − y)/n."},
        ],
    },
]
