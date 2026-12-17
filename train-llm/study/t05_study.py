"""Study guide content for Train Your Own LLM, episode 5: Sizing the Model.

Build:  python framework/study_guide.py train-llm t05
Every number comes from code/t05_sizing (sizing.json, run_<shape>.json) and code/tinyllm/encode_meta.json, or from the
arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 5",
    "title": "Sizing the Model",
    "tagline": "Wide or deep, and where the memory goes",
    "duration": "2:01",
    "intro": """<p>With about 15 million parameters to spend, should the model be wide and shallow or narrow and deep?
We compared three shapes of similar size: most parameters sit in the MLPs, training memory is dominated by activations
rather than weights, and in a 30-minute race the wide, shallow model learned fastest, both per minute and per step.
That race was short, so the scaling episode will revisit it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 and 4, and How LLMs Work on the transformer
block. Code: <code>code/t05_sizing</code> (PyTorch; about 1.5 hours).</div>""",
}

CONCEPTS = [
    {
        "title": "Where the parameters go",
        "segment": (7.7, 39.0),
        "figures": [{"t": 18.5, "caption": "Wide and shallow, or narrow and deep?"},
                    {"t": 38.5, "caption": "Three shapes of 14–16M parameters: MLP ≈ 60%, attention ≈ 30%, vocabulary "
                                           "table the rest."}],
        "body": [
            """<p>A transformer block of width d has about 4d² parameters in attention (the query, key, value and output
projections) and 8d² in the MLP (two matrices of d × 4d), so about 12d² per layer: 12 L d² for L layers, plus the
vocabulary table V × d. Three shapes of similar size: width 512 × 4 layers (14.8M), 384 × 8 (15.9M), 256 × 16
(13.8M). In all of them the MLPs hold 57–61% of the parameters and attention 28–31%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Parameters per layer grow with width squared: 12d².</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "About how many parameters (in millions) do 8 layers of width 384 hold, using 12d² "
                                    "per layer? (two decimals)",
             "answer": "About 14.16.", "why": "12 × 8 × 384² = 14,155,776 (sizing.py: 14.18M including biases).",
             "key": {"parts": [{"label": None, "value": 14.16, "tol": 0.03, "unit": None}]}},
            {"kind": "number", "q": "Doubling the width at the same depth multiplies the block parameters by how much?",
             "answer": "4.", "why": "They grow with d².",
             "key": {"parts": [{"label": None, "value": 4, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Training memory and speed",
        "segment": (39.0, 67.3),
        "figures": [{"t": 57.5, "caption": "Weights, gradients and Adam's averages: ~240 MB; the training process peaks "
                                           "at 1.2–1.7 GB."},
                    {"t": 66.5, "caption": "Speed: 4,042 / 3,712 / 3,380 tokens per second."}],
        "body": [
            """<p>Training with AdamW stores four numbers per parameter (weight, gradient, and the two running averages),
16 bytes in 32-bit floats: 220–254 MB for our shapes. The training process peaks much higher, at 1.20, 1.48 and 1.74
GB: the rest is mostly <b>activations</b>, the intermediate results saved during the forward pass for the backward
pass. They grow with batch size, context length and depth, which is why the deep model needs the most memory.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Deeper models are also slower per token on our CPU (more, smaller operations): 4,042 tokens/s for the
wide model, 3,712 for the balanced one, 3,380 for the deep one.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Training memory = 16 bytes per parameter + activations,
and the activations often dominate.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many MB do weights, gradients and Adam's two averages take for a 15.9M-parameter "
                                    "model in 32-bit floats? (nearest whole number)",
             "answer": "About 254.", "why": "15.9M × 16 bytes.",
             "key": {"parts": [{"label": None, "value": 254, "tol": 2, "unit": None}]}},
            {"kind": "tf", "q": "“Halving the batch size roughly halves the memory needed for weights and Adam's "
                                "state.”",
             "answer": "False.", "why": "Batch size changes activation memory; weights and optimiser state don't depend on it.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The race, and the context length",
        "segment": (67.3, 120.7),
        "figures": [{"t": 77.5, "caption": "30 minutes each: test loss 2.26 (wide), 2.44 (balanced), 2.68 (deep)."},
                    {"t": 97.5, "caption": "A short race (7M tokens); deeper models may catch up."},
                    {"t": 106.5, "caption": "Average story 202 tokens: a 256-token context holds a whole typical story."}],
        "body": [
            """<p>Each shape trained for 30 minutes on the real data (batch 16 × 256, learning rate 6e-4, one seed). Test
loss per token: 2.265 wide, 2.436 balanced, 2.677 deep. Not only because the wide model is faster: after the same 400
steps it was already ahead (3.16 vs 3.30 vs 3.51). These are short runs of about 7 million tokens, with one learning
rate for all shapes; deeper models often need longer or their own settings, so episode 8 revisits the choice at
scale.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The context length decides how much text the model can look back on, and costs compute and memory. Our
test stories average 202 tokens with the 4,096-piece tokenizer (5,577,592 tokens / 27,629 stories), so 256 tokens hold
a typical story.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>On a short CPU budget, the wide, shallow model learned
fastest, but compare shapes at the budget you will actually use.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How much lower was the wide model's loss than the deep model's after 30 minutes? "
                                    "(three decimals)",
             "answer": "0.412.", "why": "2.677 − 2.265.",
             "key": {"parts": [{"label": None, "value": 0.412, "tol": 0.001, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Count parameters by part.",
             "code": """n = lambda m: sum(p.numel() for p in m.parameters())
attention = sum(n(b.qkv) + n(b.proj) for b in model.blocks)
mlp = sum(n(b.fc) + n(b.out) for b in model.blocks)
print(attention, mlp, n(model.tok), 16 * n(model) / 1e6, "MB")""",
             "answer": "For the balanced shape: 4.73M, 9.45M, 1.57M and 254 MB.",
             "why": "The output layer is tied to the vocabulary table, so it adds nothing."},
        ],
    },
]
