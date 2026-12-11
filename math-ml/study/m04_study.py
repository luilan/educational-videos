"""Study guide content for Math for Machine Learning, Properly, episode 4: The SVD.

Build:  python framework/study_guide.py math-ml m04 --video math-ml/media/videos/m04_scene/1080p60/SVDVideo.mp4
Every number comes from code/m04_svd/svd.py (results.json), code/m04_svd/lora.py (lora_results.json) or from the
arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 4",
    "title": "The SVD",
    "tagline": "Rotate, stretch, rotate, and the best way to shrink a matrix",
    "duration": "2:24",
    "intro": """<p>The <b>singular value decomposition</b> writes any matrix as M = U S Vᵀ: a rotation, a stretch along
the axes, and another rotation. Keeping only the largest singular values gives the <b>best low-rank approximation</b>
(Eckart–Young). We use it to try to shrink GPT-2 (it fails: trained weights are not low rank) and to see why
<b>LoRA</b> works (fine-tuning changes are much more concentrated than the weights).</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–3. Code: <code>code/m04_svd</code>
(NumPy, PyTorch, transformers and safetensors; svd.py takes a few minutes on a CPU, lora.py about 20 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Rotate, stretch, rotate",
        "segment": (8, 39),
        "figures": [{"t": 19.5, "caption": "Any matrix: rotate (Vᵀ), stretch (S), rotate (U)."},
                    {"t": 38.0, "caption": "M = [[3, 0], [4, 5]] turns the unit circle into an ellipse with half-axes "
                                           "6.71 and 2.24: the singular values."}],
        "body": [
            """<p>Every matrix M, square or rectangular, can be written <b>M = U S Vᵀ</b>, where U and V have orthonormal
columns (rotations, possibly with a reflection) and S is diagonal with non-negative entries σ₁ ≥ σ₂ ≥ …, the
<b>singular values</b>. Read right to left: Vᵀ turns the input, S stretches each axis by its σ, U turns the result.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>For M = [[3, 0], [4, 5]] the singular values are √45 = 6.708 and √5 = 2.236: the unit circle becomes an
ellipse with those half-axes. Their product, 15, is |det M|. The singular values are the square roots of the
eigenvalues of MᵀM, which here are 45 and 5.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Any matrix = rotation · axis stretch · rotation; the stretch
factors are the singular values.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "M = [[3, 0], [4, 5]] has singular values 6.708 and 2.236. What is |det M|?",
             "answer": "15.", "why": "|det M| = product of the singular values = 3·5 − 0·4.",
             "key": {"parts": [{"label": None, "value": 15, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "The eigenvalues of MᵀM are 45 and 5. What is the largest singular value? (two "
                                    "decimals)",
             "answer": "6.71.", "why": "σ = √eigenvalue of MᵀM: √45 = 6.708.",
             "key": {"parts": [{"label": None, "value": 6.71, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“Only square matrices have an SVD.”",
             "answer": "False.", "why": "Every matrix has one; for a 768×3072 matrix S has 768 singular values.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The best rank-k approximation",
        "segment": (39, 78),
        "figures": [{"t": 60.0, "caption": "Keep the top k singular values, drop the rest. Rank 256 of a GPT-2 MLP "
                                           "matrix: 58% error, against 82% for random directions."},
                    {"t": 78.0, "caption": "Every MLP matrix of GPT-2 at rank k: perplexity on Shakespeare rises from "
                                           "60 to 2,240 at rank 256 and 401 at rank 512."}],
        "body": [
            """<p>Keep the first k terms: M<sub>k</sub> = U<sub>:k</sub> S<sub>:k</sub> V<sub>:k</sub>ᵀ. The
<b>Eckart–Young theorem</b> says no matrix of rank k is closer to M, and the error is exactly
√(σ<sub>k+1</sub>² + … + σ<sub>n</sub>²). On GPT-2's layer-5 MLP input matrix (768×3072), svd.py measured relative errors
of 84%, 58% and 31% for ranks 64, 256 and 512, matching the formula to every digit, and far below the 96%, 82% and 58%
you get by keeping k random directions.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Best is not the same as good. A rank-k 768×3072 matrix costs k·(768 + 3072) numbers, so rank 256 keeps
42% of the parameters. Cutting all 24 MLP matrices to rank 256 raises the perplexity on a Shakespeare excerpt from 60
to 2,240; rank 512 (83% of the parameters) still gives 401. The singular values of trained weights fall off slowly, so
trained weights are <b>not low rank</b>.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Truncated SVD is the optimal low-rank approximation, but it
only helps if the singular values fall off fast.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Singular values 4, 3 and 0. What is the error ‖M − M₁‖ of the best rank-1 "
                                    "approximation?",
             "answer": "3.", "why": "√(3² + 0²) = 3.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "How many numbers store a rank-64 approximation of a 768×3072 matrix?",
             "answer": "245,760.", "why": "64 × (768 + 3072) = 245,760 (vs 2,359,296 for the full matrix).",
             "key": {"parts": [{"label": None, "value": 245760, "tol": 1, "unit": None}]}},
            {"kind": "number", "q": "GPT-2 with every MLP matrix at rank 256: what perplexity did svd.py measure?",
             "answer": "About 2,240.", "why": "Up from 60 for the full model.",
             "key": {"parts": [{"label": None, "value": 2240, "tol": 5, "unit": None}]}},
        ],
    },
    {
        "title": "LoRA: low-rank changes",
        "segment": (78, 124),
        "figures": [{"t": 92.0, "caption": "Full fine-tuning on Shakespeare: held-out loss 4.29 → 3.39."},
                    {"t": 109.0, "caption": "LoRA keeps W frozen and learns A·B: rank 1 gets 87% of the gain, rank 8 "
                                            "gets 92% with 0.5% of the parameters."},
                    {"t": 123.5, "caption": "The full fine-tune's change: 24% in its top 8 directions, against 8% for "
                                            "the weight."}],
        "body": [
            """<p>Fine-tuning GPT-2 on Shakespeare for 150 steps, updating all 124 million weights, lowered the
held-out loss from 4.289 to 3.392. <b>LoRA</b> (low-rank adaptation) freezes every weight W and learns a change
W + A·B, with A of size in×r and B of size r×out; B starts at zero, so training starts from the original model. Applied
to every attention and MLP input matrix:</p>""",
            """<table><tr><th></th><th>trained numbers</th><th>held-out loss</th><th>share of the gain</th></tr>
<tr><td>full fine-tune</td><td>124.4 M</td><td>3.392</td><td>100%</td></tr>
<tr><td>LoRA, rank 1</td><td>82,944</td><td>3.511</td><td>87%</td></tr>
<tr><td>LoRA, rank 8</td><td>663,552 (0.53%)</td><td>3.461</td><td>92%</td></tr></table>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Why does a low-rank change suffice? The SVD of the change the full fine-tune made to one matrix shows it
is concentrated: its top 8 directions hold 24% of it, against 8% for the weight itself (top 64: 55% vs 30%). One caveat
from the same code: the difference between Qwen2.5-0.5B and its long, broad Instruct tuning is <i>not</i> concentrated
(top 64 directions hold 23% of the change vs 32% of the weight). Narrow adaptations are low rank; everything at once
may not be.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Weights are full rank, but a focused fine-tuning change lives
in few directions, so a rank-r update A·B captures most of it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "LoRA with rank 8 on a 768×3072 matrix: how many trainable numbers?",
             "answer": "30,720.", "why": "8 × 768 + 8 × 3072.",
             "key": {"parts": [{"label": None, "value": 30720, "tol": 1, "unit": None}]}},
            {"kind": "number", "q": "Full fine-tuning lowered the loss by 0.897 and LoRA rank 1 by 0.778. What share of "
                                    "the gain did rank 1 get, in percent?",
             "answer": "About 87%.", "why": "0.778 / 0.897 = 0.867.",
             "key": {"parts": [{"label": None, "value": 87, "tol": 1, "unit": "%"}]}},
            {"kind": "mc", "q": "Why is B initialised to zero in LoRA?",
             "options": ["To save memory", "So training starts exactly from the original model",
                         "So the rank stays below r", "Because gradients of A would be zero otherwise"],
             "answer": "B.", "why": "A·B = 0 at the start, so W + A·B = W.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "In code",
        "segment": (124, 145),
        "figures": [{"t": 134.5, "caption": "One SVD call; multiply back the first k columns; LoRA adds (x A) B."}],
        "body": [
            """<p>NumPy's <code>np.linalg.svd(W, full_matrices=False)</code> returns U, the singular values S (as a
vector) and Vᵀ. The best rank-k matrix multiplies back only the first k of each. LoRA's forward pass computes
x W + (x A) B: two thin products, never forming the full change.</p>""",
            '{fig0}',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Best rank-k approximation and its relative error.",
             "code": """U, S, Vt = np.linalg.svd(W, full_matrices=False)
W_k = (U[:, :k] * S[:k]) @ Vt[:k]
err = np.linalg.norm(W - W_k) / np.linalg.norm(W)
formula = np.sqrt((S[k:]**2).sum() / (S**2).sum())""",
             "answer": "err and formula agree (Eckart–Young); svd.py prints both.",
             "why": "The dropped terms are orthogonal, so their squared sizes add."},
        ],
    },
]
