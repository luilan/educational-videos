"""Study guide content for Interpretability, Hands-On, episode 11: A Circuit for Addition.

Build:  python framework/study_guide.py interpretability i11
Every number comes from code/i11_circuit_for_addition (circuit.py, mask.py, carry.py; 2026-12-03).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 11",
    "title": "A Circuit for Addition",
    "tagline": "Which parts of the adder does addition actually use?",
    "duration": "2:10",
    "intro": """<p>A circuit is the smallest part of a model that still does the job. We look for the one our adder uses,
by removing parts and measuring what breaks. The attention heads give a clean answer: seven of eight are essential,
and each lines up a pair of matching digits. The MLP neurons do not: no single neuron matters, yet removing a whole
layer of them destroys the model. A learned search finds 218 of 512 neurons that keep 97% accuracy on new sums, where
random sets of that size keep 2%. And the carry is not in any one neuron: it is spread across many.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 (the adder) and 2 (probes), and episode 4
(patching) for the idea of intervening on activations. Code: <code>code/i11_circuit_for_addition</code> (Python with
PyTorch; a few minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Removing parts, one at a time",
        "segment": (7.7, 58.8),
        "figures": [{"t": 17.1, "caption": "The adder gets all 1,000 held-out sums right. Which of its 8 heads and 512 "
                                           "neurons does it use?"},
                    {"t": 28.0, "caption": "Mean ablation: replace a part's output with its average over the 7,100 "
                                           "training sums."},
                    {"t": 45.1, "caption": "Seven of eight heads are essential (17–71% left without one); each looks at "
                                           "a matching pair of digits from \"=\"."},
                    {"t": 58.6, "caption": "No single neuron matters (worst: 99.2% left), but removing a whole layer of "
                                           "neurons leaves 8% or 0%."}],
        "body": [
            """<p>A <b>circuit</b> is a small part of a model that is enough for a behaviour. To find one we remove parts
and see what breaks. Our adder (episode 1) has 8 attention heads and 512 MLP neurons, and gets all 1,000 held-out sums
right.</p>""",
            "{fig0}",
            """<p>How to “remove” a part matters. Setting its output to zero gives the next layer a signal it never saw in
training. <b>Mean ablation</b> replaces the output with its average over many inputs (here the 7,100 training sums,
position by position): the part no longer carries information about this sum, but the rest of the model receives
the kind of signal it expects.</p>""",
            "{fig1}",
            """<p>Heads first. Without any one of seven heads, accuracy falls to between 17% (layer 1, head 1) and 71%
(layer 1, head 2); only layer 1, head 3 can go (98.4% left). Their attention from “=”, where the first answer digit is
predicted, shows their jobs: each looks at a matching pair of digits, both units (layer 1 head 0: 0.42 and 0.46) or
both tens. They line up the columns of the sum.</p>""",
            "{fig2}",
            """<p>Neurons next. Removing any single one of the 512 leaves at least 99.2% accuracy. Yet removing all 256
neurons of layer 1 leaves 8.4%, and all of layer 2 leaves 0%. The neurons matter as a group, not one by one.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>“No single part matters” does not mean “the parts don't
matter”: the work can be shared by many.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is mean ablation usually preferred to zero ablation?",
             "answer": "Zero may be far from any value the next layer saw in training, so the damage could come from the "
                       "strange input rather than from the missing information.",
             "why": "Mean ablation removes information while keeping the activation in its normal range."},
        ],
    },
    {
        "title": "Searching for a circuit",
        "segment": (59.3, 90.7),
        "figures": [{"t": 73.8, "caption": "Greedy pruning (on training sums, accuracy ≥ 95%): 333 neurons kept, 92% on "
                                           "new sums."},
                    {"t": 90.5, "caption": "Learned gates: 218 neurons keep 97% on new sums; random sets of 218 keep 2%."}],
        "body": [
            """<p>A greedy search: sort neurons from least to most important (by how much removing each alone hurts),
then switch them off in that order, keeping each one off only if accuracy on 1,000 training sums stays above 95% of
the baseline. It keeps 333 of the 512 neurons (with all 8 heads), and on the held-out sums the circuit gets 92.2%.
We checked it on sums it was not found on, because a circuit found and scored on the same sums can overfit them.</p>""",
            "{fig0}",
            """<p>Greedy search judges each neuron alone, and here no neuron matters alone. Optimisation does better: give
every neuron a gate between 0 and 1 (neuron = mean + gate × (neuron − mean)), freeze the model, and train the gates
with the usual loss plus a penalty for every gate left open. With the penalty at 0.05, 218 neurons (110 + 108, about
four in ten) stay open, and as a hard circuit they get 96.9% of new sums right.</p>""",
            """<p>The control is a random circuit with the same number of neurons in each layer: 2.1% on average (best of
20: 8.2%). For the greedy circuit's size it is 41%. So the circuit really is special, not just big enough. A stronger
penalty gives smaller circuits that lose accuracy: 186 neurons, 81.5%; 151, 77.3%.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Compare a circuit with a random set of the same size, and
score it on inputs it was not found on.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What fraction of the 512 neurons does the learned circuit keep (218; percent, 0 "
                                    "decimals)?",
             "answer": "43%.", "why": "218 / 512 = 0.426.",
             "key": {"parts": [{"label": None, "value": 43, "tol": 0.6, "unit": "%"}]}},
        ],
    },
    {
        "title": "Where the carry lives",
        "segment": (91.2, 122.5),
        "figures": [{"t": 104.9, "caption": "The best single carry neuron: 89%; 10 random neurons together: 94%; all 256: "
                                            "99%. Always guessing “no carry”: 55%."},
                    {"t": 115.6, "caption": "Heads: a clean circuit, one job each. Neurons: spread across hundreds."},
                    {"t": 122.3, "caption": "Learned gates in code."}],
        "body": [
            """<p>Is there a carry neuron? At “=”, the layer-1 neuron that best separates sums with a carry from sums
without (neuron 178) predicts it 88.8% of the time, and ablating it changes nothing: still 100% right on sums with
and without a carry. A probe on 10 random neurons does better (94.0%), and on all 256 it reaches 99.2%. The carry is
not stored in a neuron; it is a direction spread across many, as the probe of episode 2 found in the residual
stream.</p>""",
            "{fig0}",
            """<p>So the adder's attention heads form a clean circuit with one job each, while its arithmetic is spread
across hundreds of neurons. Both are real findings. A circuit can be real and still not small, and an honest answer
says which parts are clean and which are not.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Neurons are not always the right unit: a variable can be a
direction across many of them (superposition, episode 6).</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Gates on neurons.",
             "code": """gate = torch.sigmoid(logits)                 # one per neuron, 0 = off
n = mean + gate * (n - mean)                  # off = replaced by its average
loss = cross_entropy + lam * gate.mean()      # pay for every open gate""",
             "answer": "mask.py trains these gates for four penalties, then tests the thresholded circuit and random "
                       "circuits of the same size.",
             "why": "Try gating heads too: does the circuit drop layer 1, head 3?"},
        ],
    },
]
