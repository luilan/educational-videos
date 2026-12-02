"""Study guide content for Interpretability, Hands-On, episode 2: Linear Probes.

Build:  python framework/study_guide.py interpretability i02
Every number comes from code/i02_linear_probes (probes.py; 2026-12-02) and episode 1.
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 2",
    "title": "Linear Probes",
    "tagline": "Read a property from the activations, then test the reader",
    "duration": "1:50",
    "intro": """<p>A <b>probe</b> is a small classifier trained to read a property from a model's activations. A linear
probe reads the adder's carry perfectly after layer 1 and not at all before it, and reads the first digit long before
the output layer can. But a probe can also learn on its own: a <b>control task</b> with random labels shows how much.
The linear probe passes that test; a small neural-network probe learns the random labels almost perfectly, so it
could “find” anything. Probes show what can be decoded, not what the model uses.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the adder, the residual stream); Foundations
on logistic regression and softmax. Code: <code>code/i02_linear_probes</code> (Python with PyTorch; about 2 minutes on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "What a probe is",
        "segment": (7.7, 29.7),
        "figures": [{"t": 16.7, "caption": "A probe: activations → a linear classifier → a property (here, the carry)."},
                    {"t": 29.5, "caption": "Record the residual stream at “=” for 7,100 sums, train the probe, test it on "
                                           "1,000 new sums."}],
        "body": [
            """<p>Instead of asking what one neuron means, a <b>probe</b> asks whether a property can be read from the
activations by a simple classifier. Here: the residual stream at the “=” position (64 numbers, where the adder writes
its first digit) for each of the 7,100 training sums, a logistic-regression classifier trained to predict the
<b>carry</b> (whether the units digits sum to 10 or more), and accuracy measured on the 1,000 held-out sums.</p>""",
            "{fig0}",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A probe turns “does the model know X?” into a measurable
question: can X be decoded from these activations?</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why test the probe on sums it was not trained on?",
             "answer": "To measure whether the property is encoded in the activations in general, not whether the probe "
                       "memorised the training examples.",
             "why": "The usual train/test logic, applied to the probe."},
        ],
    },
    {
        "title": "Where the carry appears",
        "segment": (30.2, 56.4),
        "figures": [{"t": 42.7, "caption": "Linear probe for the carry: 55% before layer 1 (always guessing “no carry”), "
                                           "100% after layer 1 and after layer 2."},
                    {"t": 56.2, "caption": "The first digit after layer 1: 11.4% through the output layer (episode 1), "
                                           "93.5% with a linear probe."}],
        "body": [
            """<p>Before layer 1 the probe scores 55.4%, exactly the rate of always guessing “no carry”: the “=” token's
embedding knows nothing about the digits. After layer 1 it scores 100% (and 99.9% after layer 2): by the end of layer
1, the carry is a <b>direction</b> in the residual stream.</p>""",
            "{fig0}",
            """<p>The first answer digit tells a second story. Read through the output layer (episode 1) it was right
11.4% of the time after layer 1, but a linear probe reads it at 93.5%. Information can be present before it is in the
format the output layer reads; layer 2's job includes putting it there.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Probes find information earlier than the output layer can,
because they are trained for exactly that reading.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "45 of the 100 (a units, b units) pairs carry. If the test sums were spread evenly "
                                    "over pairs, what accuracy would always guessing “no carry” get (whole percent)?",
             "answer": "55%.", "why": "55 of 100 pairs do not carry; our test set gives 55.4%.",
             "key": {"parts": [{"label": None, "value": 55, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "The control task",
        "segment": (56.9, 86.3),
        "figures": [{"t": 71.7, "caption": "Control: a random label per pair of units digits. Linear probe after layer 1: "
                                           "carry 100%, random label 67%; selectivity 33 points."},
                    {"t": 86.1, "caption": "A small neural-network probe: carry 100%, random label 98.5%: it learns the "
                                           "task itself."}],
        "body": [
            """<p>A probe can succeed for the wrong reason: if the activations encode the units digits, a flexible
enough probe can compute any function of them, including the carry, even if the model never did. The <b>control
task</b> (Hewitt &amp; Liang, 2019) measures this: give each of the 100 (a units, b units) pairs a random but fixed
label, with the same balance as the carry. The model never computed it. The linear probe after layer 1 gets 67% on it
against 100% on the carry: a <b>selectivity</b> of 33 points.</p>""",
            "{fig0}",
            """<p>A more powerful probe (one hidden layer of 256 units) also reads the carry perfectly, but it reads
the random label at 98.5%: selectivity of 1.5 points. It learns the task itself, so its success says almost nothing
about the model.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Selectivity = accuracy on the property − accuracy on a control;
simple probes keep it high.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A probe with higher accuracy is always a better probe.”",
             "answer": "False.", "why": "The MLP probe was at least as accurate on the carry, but it also learned random "
                                        "labels (98.5%), so its accuracy does not show what the model computed.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Decodable is not used",
        "segment": (86.8, 104.7),
        "figures": [{"t": 97.8, "caption": "A probe shows information can be decoded, not that the model uses it; keep "
                                           "probes simple, run a control, and intervene to show use."},
                    {"t": 104.5, "caption": "One linear layer on recorded activations, and the same probe on random "
                                            "labels."}],
        "body": [
            """<p>Even a selective probe only shows that the information is <i>there</i>. Whether the model <i>uses</i>
it is a causal question: change the activation and see whether the output changes. That is activation patching
(episode 4). Probes are cheap and useful for finding where to look; interventions decide.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Probes locate information; interventions establish
use.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A probe and its control.",
             "code": """probe = nn.Linear(64, 2)
fit(probe, acts["resid.1"], carry)
fit(control, acts["resid.1"], random_label)""",
             "answer": "probes.py trains linear and MLP probes for the carry, the first digit, a's units digit and the "
                       "control, at every stage.",
             "why": "Always report both numbers."},
        ],
    },
]
