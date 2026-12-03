"""Study guide content for Interpretability, Hands-On, episode 13: Interpretability Illusions.

Build:  python framework/study_guide.py interpretability i13
Every number comes from code/i13_illusions (decodable.py, lookalike.py, neurons.py; 2026-12-03).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 13",
    "title": "Interpretability Illusions",
    "tagline": "Three ways an explanation can look right and be wrong",
    "duration": "2:07",
    "intro": """<p>Three illusions, each reproduced on our own models with the check that exposes it. A probe reads
“is the first number larger?” from the adder, yet deleting that direction leaves the adder perfect: decodable is not
used. Two heads of the induction model each look essential, yet removing both hurts less than removing either: single
ablations do not add up, and zeroing versus averaging changes the answer. And a Qwen neuron that seems to be about the
word “a” on our texts fires twice as strongly on “soft” and “tiny” in everyday text: what a neuron means depends on the
data you look at.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 2 (probes), 10 (induction heads) and 11 (ablation).
Code: <code>code/i13_illusions</code> (Python with PyTorch and transformers; about 25 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Readable is not used",
        "segment": (7.7, 47.7),
        "figures": [{"t": 15.6, "caption": "Three illusions, each with the check that exposes it."},
                    {"t": 34.5, "caption": "A probe reads “first > second” at 74% (guessing 50%); delete its direction and it "
                                           "reads 55%, while the adder still gets 100%."},
                    {"t": 47.5, "caption": "Deleting the carry's directions hurts more than random ones: 3 directions, 69% vs "
                                           "87%."}],
        "body": [
            """<p>A probe that reads a property shows the information is there, not that the model uses it (episode 2's
control task showed a probe can even learn on its own). The check is <b>amnesic probing</b> (Elazar et al., 2021):
delete what the probe reads and see whether the model's behaviour changes.</p>""",
            "{fig0}",
            """<p>After layer 1, at “=”, a linear probe reads from the adder whether the first number is larger than the
second, 74% of the time (guessing: 50%). The sum does not need this. We project the probe's direction out of the
residual stream at every position (u ← u − (u·w)w): a new probe now reads only 55%, and the adder still gets all 1,000
test sums right.</p>""",
            "{fig1}",
            """<p>For the carry, which the sum does need, one direction is not enough: the carry is spread out (episode 11),
and the probe still reads 94% after one deletion. Repeating (iterative nullspace projection) with 3 directions, the
adder falls to 69%, against 87% for 3 random directions. The difference is the evidence of use.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Decodable means present. Used means that removing it changes
behaviour, by more than removing something random.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why compare with deleting random directions rather than with the intact model?",
             "answer": "Deleting any directions damages the model somewhat; only damage beyond the random baseline is "
                       "evidence that the deleted information was used.",
             "why": "3 random directions already drop the adder to 87%."},
        ],
    },
    {
        "title": "Removing parts one at a time",
        "segment": (48.2, 80.2),
        "figures": [{"t": 61.7, "caption": "Layer 2, head 1 looks like an induction head (score 0.67); removing it moves the "
                                           "loss only from 0.17 to 0.20."},
                    {"t": 80.0, "caption": "Removing head 2 or 3 alone: about 2. Removing both: 1.65 (averaged) or 0.65 "
                                           "(zeroed)."}],
        "body": [
            """<p>Episode 10's model, retrained with the same seed. Its layer-2 head 1 puts 67% of its attention exactly
where an induction head should, yet removing it raises the loss on predictable tokens only from 0.17 to 0.20. An
attention pattern can look like the mechanism without being needed.</p>""",
            "{fig0}",
            """<p>The opposite surprise: heads 2 and 3 each look essential, since removing either raises the loss to about
2 (1.99 and 2.05 when replaced by their average output). Removing both at once raises it only to 1.65, less than either
alone. The heads interact: what one writes is partly compensated or corrected by the other, so their effects do not
add. In real models, other heads can even take over a removed head's job (“backup” heads, Wang et al., 2022; the Hydra
effect, McGrath et al., 2023).</p>""",
            """<p>The method matters too: setting the two heads to zero instead of their average gives 0.65 instead of 1.65.
Zeroing creates activations the model never saw; averaging keeps them in range (episode 11).</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>One-at-a-time ablations miss interactions. Remove parts
together, and say how they were removed.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "If the effects of removing heads 2 and 3 added up, what would the loss be (intact 0.17, "
                                    "each alone 1.99 and 2.05, averaged; 2 decimals)?",
             "answer": "3.87.", "why": "0.17 + (1.99 − 0.17) + (2.05 − 0.17) = 3.87; the real value is 1.65.",
             "key": {"parts": [{"label": None, "value": 3.87, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "The meaning depends on the data",
        "segment": (80.7, 119.6),
        "figures": [{"t": 94.8, "caption": "Neuron 2554 of Qwen's layer 12: “a” on our texts (top 1.13); “soft”, “short”, "
                                           "“tiny” on everyday text (top 2.17)."},
                    {"t": 106.3, "caption": "200 neurons: two halves of our texts share 26% of top words; our texts and "
                                            "everyday text 12%; 46% share none."},
                    {"t": 113.4, "caption": "Each illusion has its check."},
                    {"t": 119.4, "caption": "Deleting the direction a probe reads."}],
        "body": [
            """<p>A neuron's or feature's meaning is usually read from the inputs where it fires most (episode 8). Those
inputs come from some dataset. Bolukbasi et al. (2021) showed that the same neuron can look like different concepts
on different datasets. We compare our own episode texts (all about AI) with text Qwen wrote about 30 everyday topics.</p>""",
            "{fig0}",
            """<p>Neuron 2554 in layer 12 looks like a neuron for the word “a” on our texts (“multiply the input by a bigger
number”), with top activation 1.13. On everyday text it fires almost twice as strongly (2.17) on “soft”, “short” and
“tiny”, words that are rare in our texts. Neither list is wrong; each shows only what that dataset contains.</p>""",
            """<p>Over 200 random neurons, two random halves of our texts share 26% of their top-10 words, but our texts and
everyday text share 12%, and for 46% of the neurons they share none (12% between the halves). The corpora are small
(about 8,300 tokens each), so the numbers show the size of the effect, not a precise rate.</p>""",
            "{fig1}",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>Top examples describe a neuron on one dataset. Check an
interpretation on different data before trusting it.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Delete the direction a probe reads.",
             "code": """w = probe.weight / probe.weight.norm()     # the direction the probe reads
P = torch.eye(64) - torch.outer(w, w)      # a projection that removes it
resid1 = resid1 @ P                        # ...from the residual stream""",
             "answer": "decodable.py repeats this 6 times for the carry and for a > b, and compares with random "
                       "directions.",
             "why": "Try a property the adder needs only for 3-digit answers: is a + b ≥ 100?"},
        ],
    },
]
