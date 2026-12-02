"""Interpretability, Hands-On, episode 8 — Reading the Features. One entry per narration section.

Every number comes from code/i08_reading_features (label.py; 2026-12-02) and episode 7.
"""
TITLE = "Reading the Features"
TAGLINE = "A label is a hypothesis: test it on new text"
NEXT = "Steering"
SECTIONS = [
    # 1. Hook
    "Our sparse autoencoder has four thousand and ninety-six features. Reading each one's top examples by hand doesn't scale, and it "
    "can fool us. So we let a language model write the labels, and then we test them, following OpenAI's automatic "
    "interpretability work from 2023.",
    # 2. Method
    "For forty random features, Claude sees the five windows where the feature fires most, and writes a short label. "
    "Then, in a separate call, given only the label, it predicts the feature's activation on every token of ten new "
    "windows. The score: the correlation between predicted and real activations.",
    # 3. Control
    "The control: the same prediction, but with the label of a different feature. If labels carried no information, "
    "both would score the same.",
    # 4. Results
    "The real labels average zero point five five. The control labels: zero point zero one. Twenty-four of the forty "
    "labels score above zero point five. Seven score below zero point two.",
    # 5. Good labels
    "The best are crisp: the multiplication sign between dimensions, zero point nine eight. The word embedding, zero "
    "point nine seven. Million or billion after a number, zero point nine three.",
    # 6. Bad labels
    "The worst are too narrow. Start of NumPy scores zero: on new text, the feature fires on other things. A label "
    "about the cat sat on the mat latched onto one vivid example; the feature fires on word pieces like mat, lat and "
    "at. And for one feature, another feature's label "
    "predicted it better than its own.",
    # 7. Lesson
    "So the top examples show where a feature fires most, not everything it does. A label is a hypothesis: score it on "
    "new text, against a control. About half of these features are well described.",
    # 8. Code
    "In code: predicted activations from the label, true activations from the autoencoder, and their correlation.",
    # 9. Next
    "Next: steering. If a direction means something, can we push the model with it?",
]
