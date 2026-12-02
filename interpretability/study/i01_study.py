"""Study guide content for Interpretability, Hands-On, episode 1: Opening the Box.

Build:  python framework/study_guide.py interpretability i01
Every number comes from code/i01_opening_the_box (adder.py, opening.py; 2026-12-02).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 1",
    "title": "Opening the Box",
    "tagline": "Every number a model computes can be recorded",
    "duration": "1:47",
    "intro": """<p>Nothing inside a neural network is hidden: every number it computes can be recorded. This lesson
opens a tiny transformer that adds two-digit numbers and records one full forward pass. Two first readings come
straight from the recording: the answer becomes readable only after the last layer, and in layer 1 each attention head
looks at the two digits in one column. But a recording is not an explanation: the rest of the series is about methods
that turn numbers into explanations, each checked by a test that could prove it wrong.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How LLMs Work (transformers, attention, the residual
stream) and Deep Dive's episode on the residual stream. Code: <code>code/i01_opening_the_box</code> (Python with
PyTorch; about 5 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The model and its activations",
        "segment": (7.7, 45.9),
        "figures": [{"t": 20.3, "caption": "Not a black box: every number a model computes can be recorded."},
                    {"t": 32.7, "caption": "The adder: 2 layers, 64 dimensions, 4 heads per layer, 102,413 parameters; "
                                           "1,000 of 1,000 test sums right."},
                    {"t": 45.7, "caption": "One pass over “47+38=85.” records 9,288 numbers: residual stream, attention "
                                           "weights, MLP neurons."}],
        "body": [
            """<p>“Black box” describes how hard a network is to understand, not what we can see: every intermediate
number can be recorded. The subject of this series' tiny-model episodes is the <b>adder</b>: the transformer of
Reinforcement Learning for LLMs (2 layers, 64 dimensions, 4 heads per layer, 102,413 parameters) trained with full
supervision on 7,100 sums. It answers all 1,000 held-out sums right, so there is a clean behaviour to explain.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>One forward pass over “47+38=85.” (9 input positions) produces 9,288 numbers: the <b>residual stream</b>
before layer 1 and after each layer (3 × 9 × 64), the <b>attention weights</b> of 8 heads (2 × 4 × 9 × 9) and the
<b>MLP neurons</b> (2 × 9 × 256), plus each layer's attention and MLP outputs.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Interpretability starts from complete access: the difficulty
is meaning, not visibility.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many attention weights do 2 layers × 4 heads compute over 9 positions (each "
                                    "position attends to every position, masked or not)?",
             "answer": "648.", "why": "2 × 4 × 9 × 9 = 648.",
             "key": {"parts": [{"label": None, "value": 648, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Reading the residual stream",
        "segment": (46.4, 63.5),
        "figures": [{"t": 63.3, "caption": "Probability of the right first digit when each stage is read through the "
                                           "output layer: 6% before layer 1, 11% after layer 1, 99.9% after layer 2."}],
        "body": [
            """<p>Any point of the residual stream can be read through the model's own output layer (the final layer
norm and the unembedding): what would the model predict if this were the last layer? This is the <b>logit lens</b>,
here on a tiny model. Averaged over the 1,000 test sums, the right first digit gets probability 6% before layer 1,
11% after layer 1 (around chance, 1 in 10) and 99.9% after layer 2. The answer is written at the very end.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Reading intermediate layers with the output layer shows when
an answer becomes available, not how it was computed.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Because layer 1's readout is near chance, layer 1 does nothing useful for the answer.”",
             "answer": "False.", "why": "The readout only tests whether the answer is already decodable by the output "
                                        "layer; layer 1 can prepare information (aligned digits, a carry) that layer 2 "
                                        "uses.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Where the heads look",
        "segment": (64.0, 79.3),
        "figures": [{"t": 79.1, "caption": "Layer 1 attention while writing the first digit: heads 2 and 3 look at both "
                                           "tens digits, heads 1 and 4 at both units digits."}],
        "body": [
            """<p>Attention weights show where each head reads from. When the adder writes the first digit, every head
in layer 1 splits its attention between the two digits in one column: heads 2 and 3 put about 0.4 on each tens digit,
heads 1 and 4 about 0.3-0.45 on each units digit. The heads line up the columns, as in adding by hand. Attention says
where information is read from, not what is done with it.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Attention patterns are a direct, cheap first look at how a
model routes information.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "To write the first (tens) digit of a sum like 47+38, why would the model need the "
                                   "units digits too?",
             "answer": "Because of the carry: 7 + 8 = 15 adds 1 to the tens column (4 + 3 + 1 = 8).",
             "why": "The tens digit depends on both columns."},
        ],
    },
    {
        "title": "A recording is not an explanation",
        "segment": (79.8, 100.8),
        "figures": [{"t": 93.7, "caption": "Layer 2, neuron 5 is 2.04 on 47+38: is it the carry? The number alone cannot "
                                           "say."},
                    {"t": 100.6, "caption": "Record every activation in a dictionary; read any of them with the output "
                                            "layer."}],
        "body": [
            """<p>The recording tells us what happened, not why. In layer 2, neuron 5 takes the value 2.04 on this sum.
Is it the carry? Nothing in the number says. Turning activations into explanations needs methods, such as probes,
patching, features and circuits, and each needs a test that could prove it wrong. That is the plan of this series.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Interpretability = methods that assign meaning to
activations + tests that check the meaning.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Record and read.",
             "code": """rec = {}
logits = model(idx, rec)
guess = model.head(model.ln(rec["resid.1"]))""",
             "answer": "opening.py records the pass and computes the readout and attention averages.",
             "why": "A dictionary of activations is the starting point of every later method."},
        ],
    },
]
