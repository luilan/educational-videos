"""Math for Machine Learning, Properly, episode 16 — KL Divergence (series finale). One entry per narration section.

Numbers come from code/m16_kl_divergence/kl.py (two coins; fitting a Gaussian to two peaks; GPT-2 small vs a copy
fine-tuned on Shakespeare; 11 Dec 2026).
"""
TITLE = "KL Divergence"
TAGLINE = "The extra cost of a wrong model, and why it isn't a distance"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "The last idea in this course: KL divergence. It measures how different two probability distributions are, and "
    "language model training uses it everywhere. But it is not a distance.",
    # 2. Definition
    "KL of p from q is the cross-entropy minus the entropy: the extra bits you pay for predicting with q when the truth "
    "is p. A fair coin predicted as ninety-ten costs zero point seven four extra bits. Swap the two, and it's zero point "
    "five three. The order matters.",
    # 3. Forward vs reverse
    "That asymmetry changes what you get. Fit one bell curve to a distribution with two peaks. Minimise KL of p from q, "
    "and the curve must cover everywhere the data lives: it sits in the middle, wide. Minimise it the other way, and "
    "the curve must avoid places the data doesn't go: it picks one peak and hugs it.",
    # 4. Fine-tune
    "Now a real pair of models. Fine-tune GPT-2 on Shakespeare. Its loss on held-out Shakespeare falls from three point "
    "three nine to two point seven. But on modern English, the narration of this very course, it rises from three point "
    "six eight to four point two six.",
    # 5. Token by token
    "Measure the KL between the two models' predictions, token by token. On Shakespeare it averages one point four three "
    "bits, with huge spikes, over twenty bits, right after line breaks, where the two models disagree about how the "
    "next line starts.",
    # 6. Asymmetry
    "And it's asymmetric on real models too: measured the other way round, the same text gives zero point eight eight "
    "bits.",
    # 7. Uses
    "This is why KL shows up in training. Reinforcement learning from feedback adds a KL penalty from the original "
    "model, a leash against drifting like this. Distillation trains a small student to minimise its KL from a large "
    "teacher.",
    # 8. Code
    "In code: take both log-softmaxes, and sum p times the difference of the logs.",
    # 9. Finale
    "That's the end of Math for Machine Learning, Properly: linear algebra, calculus and optimisation, probability, and "
    "information theory, each measured on real models. Thanks for watching.",
]
