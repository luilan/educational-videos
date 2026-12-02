"""Study guide content for Interpretability, Hands-On, episode 8: Reading the Features.

Build:  python framework/study_guide.py interpretability i08
Every number comes from code/i08_reading_features (label.py; 2026-12-02) and episode 7.
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 8",
    "title": "Reading the Features",
    "tagline": "A label is a hypothesis: test it on new text",
    "duration": "2:05",
    "intro": """<p>An SAE gives thousands of features but no meanings. We let Claude write a short label for 40 of them
from their strongest examples, then test each label: given only the label, Claude predicts the feature's activation on
new text, and we measure the correlation with the real activations. Real labels average 0.55; another feature's label
averages 0.01. The best labels are crisp (0.98); the worst latch onto narrow examples and miss what else the feature
does.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 7 (the SAE and its features). Code:
<code>code/i08_reading_features</code> (Python with PyTorch and transformers, plus the <code>claude</code> CLI; about 8
minutes and 120 short Claude calls).</div>""",
}

CONCEPTS = [
    {
        "title": "Labels by a language model",
        "segment": (7.7, 53.2),
        "figures": [{"t": 25.4, "caption": "4,096 features: reading them by hand does not scale; let a language model write "
                                           "labels, then test them (Bills et al., OpenAI, 2023)."},
                    {"t": 44.6, "caption": "Label from the 5 strongest windows; from the label alone, predict activations on "
                                           "10 new windows; score = correlation with the real activations."},
                    {"t": 53.0, "caption": "Control: the same prediction with another feature's label."}],
        "body": [
            """<p>Episode 7's SAE has 4,096 features. Reading each one's top examples by hand does not scale and invites
over-interpretation. <b>Automatic interpretability</b> (Bills et al., “Language models can explain neurons in language
models”, OpenAI, 2023) uses a language model to write explanations and then scores them.</p>""",
            "{fig0}",
            """<p>For 40 random features (firing on 0.2-5% of tokens), Claude sees the 5 windows of 16 tokens where the
feature fires most, with the activations marked, and writes a short label. In a separate call, given only the label,
it predicts the activation (0-10) of every token in 10 new windows: the 5 strongest and 5 random ones from text the
labeler never saw. The score is the correlation between predicted and real activations.</p>""",
            "{fig1}",
            """<p>The control repeats the prediction with the label of a different feature. If labels carried no
information about their own feature, both scores would be the same.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A label is good if it lets someone predict when the feature
fires on new text.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why include 5 random windows, not only the 5 strongest, in the scoring set?",
             "answer": "To test that the label also predicts where the feature does not fire; on strong windows alone a "
                       "label could score well just by predicting high everywhere.",
             "why": "Specificity needs negatives."},
        ],
    },
    {
        "title": "How good are the labels?",
        "segment": (53.8, 98.9),
        "figures": [{"t": 66.2, "caption": "Correlation for 40 features: real labels mean 0.55, control labels 0.01; 24 above "
                                           "0.5, 7 below 0.2."},
                    {"t": 79.1, "caption": "The best labels are crisp: “×” between dimensions 0.98, “embedding” 0.97, "
                                           "“million/billion” 0.93."},
                    {"t": 98.7, "caption": "The worst are too narrow: “start of NumPy” 0.00, “the cat sat on the mat” 0.27, "
                                           "and one where another feature's label scored higher."}],
        "body": [
            """<p>The real labels average a correlation of 0.55; the control labels 0.01. 24 of the 40 labels score above
0.5 and 7 below 0.2.</p>""",
            "{fig0}",
            """<p>The best labels name something crisp: the multiplication sign × between dimensions (0.98), the word
“embedding” (0.97), “million” or “billion” after a number (0.93).</p>""",
            "{fig1}",
            """<p>The worst are too narrow. “Start of NumPy” scores 0.00: in the scoring text the feature fires on words
like “ search” and “ judgment”, which the label does not mention. A label about “the cat sat on the mat” latched onto
one vivid example; across the held-out text the feature fires on word pieces like mat, lat, sam and at. And for one
feature (2164) another feature's label predicted it better (0.34) than its own (0.17).</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Top examples show where a feature fires most, not everything it
does.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a label describes the top examples correctly, it will score well.”",
             "answer": "False.", "why": "“Start of NumPy” described the top examples but scored 0.00: on new text the "
                                        "feature fired on other words.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Labels are hypotheses",
        "segment": (99.4, 118.9),
        "figures": [{"t": 111.5, "caption": "Top examples ≠ everything a feature does; a label is a hypothesis scored on new "
                                            "text against a control; about half are well described."},
                    {"t": 118.7, "caption": "Predicted activations from the label, true activations from the SAE, and their "
                                            "correlation."}],
        "body": [
            """<p>A feature label is a hypothesis about when the feature fires. Scoring it on new text against a control
turns it into a measurement, and here about half of the features are well described. Caveats: 40 features, one SAE,
narrow training text, and one labeler.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Never trust a feature label you have not scored.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Scoring a label.",
             "code": """pred = simulate(label, tokens)
true = sae.encode(h)[:, k]
score = corrcoef(pred, true)""",
             "answer": "label.py does this for 40 features, with a control label for each.",
             "why": "One correlation per label, and one for its control."},
        ],
    },
]
