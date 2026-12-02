"""Study guide content for Interpretability, Hands-On, episode 6: Superposition in a Toy Model.

Build:  python framework/study_guide.py interpretability i06
Every number comes from code/i06_superposition (toy.py; 2026-12-02).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 6",
    "title": "Superposition in a Toy Model",
    "tagline": "More features than dimensions",
    "duration": "1:51",
    "intro": """<p>Why do single neurons often respond to several unrelated things? One explanation is
<b>superposition</b>: a network can store more features than it has dimensions when the features are rarely active at
the same time. In the toy model of Elhage et al. (2022), five features squeezed into two dimensions are kept two at a
time when dense, four (in antipodal pairs) at sparsity 0.7, and all five, as a pentagon, at sparsity 0.97. With twenty
features in five dimensions, the count per dimension rises from 1 to 2.4 as features get sparser.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1-2; Deep Dive's episode on superposition;
Foundations on dot products and ReLU. Code: <code>code/i06_superposition</code> (Python with PyTorch; about 2 minutes
on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The toy model",
        "segment": (7.7, 38.9),
        "figures": [{"t": 21.7, "caption": "One neuron, several unrelated meanings: superposition stores more features than "
                                           "dimensions if they are rarely active together."},
                    {"t": 38.7, "caption": "Five features → W → two numbers → ReLU(Wᵀh + b) → five features; importance "
                                           "0.7^i; sparsity S = the chance a feature is zero."}],
        "body": [
            """<p>Neurons in real models are often <b>polysemantic</b>: one neuron responds to several unrelated things.
<b>Superposition</b> is one explanation: if features are rarely active at the same time, a network can represent more
of them than it has dimensions, accepting a little interference.</p>""",
            "{fig0}",
            """<p>The toy model (Elhage et al., Anthropic, arXiv 2209.10652, September 2022) makes this measurable. Five
features x are compressed into two numbers h = W x and reconstructed as x' = ReLU(Wᵀ h + b). Feature i has importance
0.7<sup>i</sup> in the loss; each feature is zero with probability S, the <b>sparsity</b>, and otherwise uniform in
[0, 1]. The columns of W are the features' directions in the 2-D hidden space.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Superposition is a trade: more features, at the cost of
interference between them.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Two features both have unit-length directions at 72° to each other. What is their dot "
                                    "product (the interference), to 2 decimals?",
             "answer": "0.31.", "why": "cos 72° ≈ 0.309.",
             "key": {"parts": [{"label": None, "value": 0.31, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "From two features to a pentagon",
        "segment": (39.4, 73.5),
        "figures": [{"t": 48.3, "caption": "Dense (S = 0): the 2 most important features at right angles; the other 3 "
                                           "dropped, like PCA."},
                    {"t": 61.9, "caption": "S = 0.7: four features as two antipodal pairs at right angles; the ReLU removes "
                                           "the negative half."},
                    {"t": 73.3, "caption": "S = 0.97: all five, about 72° apart (a pentagon); negative biases (≈ −0.22) "
                                           "filter the overlaps."}],
        "body": [
            """<p>With dense features (S = 0) the model keeps the two most important features at right angles and drops
the other three: with every feature active, any overlap would cost too much. This is what principal components would
do.</p>""",
            "{fig0}",
            """<p>At S = 0.7 (and 0.9) it keeps four, as two <b>antipodal pairs</b> (opposite directions) at right angles.
When one feature of a pair is active, its partner's reconstruction comes out negative, and the ReLU sets it to zero, so
opposite directions barely interfere.</p>""",
            "{fig1}",
            """<p>At S = 0.97 (and 0.99) all five are represented, about 72° apart: a <b>pentagon</b>. Neighbours now
overlap (dot product ≈ 0.3 × their lengths), so the biases turn negative (mean −0.22) to cut off small false
activations.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>The sparser the features, the more of them share the same
dimensions, in regular geometric arrangements.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does an antipodal pair interfere less than two features at 90° would, in this "
                                   "model?",
             "answer": "With a ReLU, the partner's reconstruction is negative and clipped to zero; at 90° there is no "
                       "overlap, but only two directions fit orthogonally in 2-D, while antipodal pairs let four fit.",
             "why": "The nonlinearity makes negative interference free."},
        ],
    },
    {
        "title": "Features per dimension",
        "segment": (74.0, 104.6),
        "figures": [{"t": 82.9, "caption": "20 features in 5 dimensions: 1 per dimension when dense, 2.0 from sparsity 0.8, "
                                           "2.4 at 0.995."},
                    {"t": 97.6, "caption": "Directions ≠ features one to one; sparse features share dimensions; one reason "
                                           "neurons look like mixtures."},
                    {"t": 104.4, "caption": "Compress with W, decompress with Wᵀ, add a bias, apply a ReLU."}],
        "body": [
            """<p>With twenty features in five dimensions, the number represented per dimension rises with sparsity:
1.0 when dense, 1.4 at S = 0.5, 2.0 from 0.8 to 0.95, 2.2 at 0.98-0.99 and 2.4 at 0.995.</p>""",
            "{fig0}",
            """<p>So directions in a network need not correspond one to one with features, and a single neuron (one
direction) can carry parts of several features. To read such a network we need to unpack the superposition: that is
what sparse autoencoders try (next episode).</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Sparse features can outnumber dimensions; interpretation must
look for directions, not single neurons.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The toy model.",
             "code": """h = x @ W.T
x_hat = relu(h @ W + b)
loss = (importance * (x - x_hat) ** 2).sum(-1).mean()""",
             "answer": "toy.py trains it for each sparsity; try 10 features in 3 dimensions.",
             "why": "Three lines contain the whole phenomenon."},
        ],
    },
]
