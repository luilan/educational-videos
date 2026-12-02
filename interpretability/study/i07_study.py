"""Study guide content for Interpretability, Hands-On, episode 7: Training a Sparse Autoencoder.

Build:  python framework/study_guide.py interpretability i07
Every number comes from code/i07_sparse_autoencoder (sae.py, build_corpus.py; 2026-12-02).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 7",
    "title": "Training a Sparse Autoencoder",
    "tagline": "Unpack superposition into a dictionary of features",
    "duration": "2:16",
    "intro": """<p>A <b>sparse autoencoder</b> (SAE) rewrites each activation as a sparse combination of learned
directions, hoping each direction is one feature. Trained on Qwen2.5-0.5B's layer-12 residual stream (our own text,
about 144,000 tokens), its penalty sets a trade-off between sparsity and reconstruction. The middle setting uses 36 of
4,096 features per token and, spliced back into the model, closes 99% of the loss gap; one setting even beats the
model, a warning about the evaluation text. Many features read like concepts.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 6 (superposition); Deep Dive's episode on sparse
autoencoders. Code: <code>code/i07_sparse_autoencoder</code> (Python with PyTorch and transformers; about an hour on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The sparse autoencoder",
        "segment": (7.7, 41.6),
        "figures": [{"t": 20.3, "caption": "A dense activation is rewritten as a few active features from a large "
                                           "dictionary."},
                    {"t": 41.4, "caption": "Qwen's residual stream after layer 12 (896 numbers), about 144,000 tokens of our "
                                           "own text, 4,096 features; loss = reconstruction + λ × total activation."}],
        "body": [
            """<p>Superposition (episode 6) means features are directions that need not align with neurons, and there may
be more of them than dimensions. A <b>sparse autoencoder</b> tries to recover them: an encoder f = ReLU(W<sub>enc</sub>
(x − b<sub>dec</sub>) + b<sub>enc</sub>) with many more features than dimensions, and a decoder x̂ = W<sub>dec</sub> f +
b<sub>dec</sub> whose columns (the feature directions) have unit length. The loss rewards reconstructing x while using
few features: ‖x − x̂‖² + λ Σ f.</p>""",
            "{fig0}",
            """<p>Here: Qwen2.5-0.5B's residual stream after layer 12 (896 numbers per token), recorded on about 144,000
training tokens of this repository's own narration and study guides (and 15,777 held-out tokens), and a dictionary of
4,096 features.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>An SAE trades reconstruction for sparsity, hoping that sparse
directions are interpretable features.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why keep the decoder columns at unit length?",
             "answer": "Otherwise the model could shrink the activations f (lowering the L1 penalty) and grow the decoder "
                       "columns to compensate, defeating the sparsity penalty.",
             "why": "The penalty must measure how much each feature is used, not its scale."},
        ],
    },
    {
        "title": "The trade-off, measured inside the model",
        "segment": (42.1, 94.0),
        "figures": [{"t": 59.3, "caption": "λ small: 251 features per token, 83% variance; middle: 36, 70%; large: 4.6, "
                                           "39%, 1,879 features never fire."},
                    {"t": 78.5, "caption": "Next-token loss: original 4.09, layer 12 replaced by its mean 7.95, middle SAE "
                                           "4.13: 99% of the gap closed."},
                    {"t": 93.8, "caption": "The small-λ SAE scores 4.03, below the original: “101.5% recovered” is a warning "
                                           "sign about the evaluation text."}],
        "body": [
            """<p>The penalty λ sets the trade-off. With a small penalty each held-out token uses 251 features and the
reconstruction explains 83% of the variance; the middle penalty uses 36 features and explains 70%; a large penalty
uses 4.6 features, explains 39% and leaves 1,879 features that never fire (<b>dead features</b>).</p>""",
            "{fig0}",
            """<p>Variance explained is not the test that matters. Splice the reconstruction back into the model and
measure next-token loss on held-out text: 4.09 for the original model, 7.95 with layer 12's output replaced by its
average, 4.13 with the middle SAE. The SAE closes 98.8% of that gap (<b>loss recovered</b>).</p>""",
            "{fig1}",
            """<p>The small-penalty SAE scores 4.03, better than the model itself (101.5% recovered). It was trained on
the same kind of text, and on held-out text of that kind its reconstruction helps a little. Loss recovered above 100%
means the evaluation text is too close to the training text.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Judge an SAE by the model's loss with it spliced in, on text
unlike its training text.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Original loss 4.09, mean-ablated 7.95, with SAE 4.13. What fraction of the gap does "
                                    "the SAE close (2 decimals)?",
             "answer": "0.99.", "why": "(7.95 − 4.13) / (7.95 − 4.09) = 3.82 / 3.86 ≈ 0.99.",
             "key": {"parts": [{"label": None, "value": 0.99, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "What the features look like",
        "segment": (94.5, 129.8),
        "figures": [{"t": 110.1, "caption": "Features 1321 (“-digit”), 2050 (“input”), 3366 (large counts) and 2640 (“=” "
                                            "after a symbol), with their top contexts; 4,092 of 4,096 fire."},
                    {"t": 123.3, "caption": "A sparse list of candidate features: choose λ by the trade-off, test inside the "
                                            "model, remember the text is narrow."},
                    {"t": 129.6, "caption": "Encode with a ReLU, decode with unit-length directions, add an L1 penalty."}],
        "body": [
            """<p>Many features of the middle SAE read like concepts when we look at the tokens where they fire most:
feature 1321 on “-digit” in “two-digit” and “three-digit”, 2050 on “input(s)”, 3366 on “dozens”, “hundreds” and
“thousands”, 2640 on “=” after a parameter symbol (β =, ε =). 4,092 of the 4,096 features fire somewhere in the
held-out text.</p>""",
            "{fig0}",
            """<p>Two cautions. Our training text is narrow (explanations of machine learning), so the features reflect
it. And reading a feature from its top examples can mislead: the next episode tests such labels.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>An SAE gives candidate features; whether a label is right is a
separate question.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The SAE in three lines.",
             "code": """f = relu((x - b_dec) @ W_enc.T + b_enc)
x_hat = f @ W_dec.T + b_dec
loss = ((x - x_hat) ** 2).sum(-1).mean() + lam * f.sum(-1).mean()""",
             "answer": "sae.py trains three λ values and splices each SAE into the model.",
             "why": "Remember to renormalise W_dec's columns after every step."},
        ],
    },
]
