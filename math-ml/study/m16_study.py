"""Study guide content for Math for Machine Learning, Properly, episode 16: KL Divergence (series finale).

Build:  python framework/study_guide.py math-ml m16 --video math-ml/media/videos/m16_scene/1080p60/KLVideo.mp4
Every number comes from code/m16_kl_divergence/kl.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 16",
    "title": "KL Divergence",
    "tagline": "The extra cost of a wrong model, and why it isn't a distance",
    "duration": "2:17",
    "intro": """<p>The <b>Kullback–Leibler divergence</b> KL(p ‖ q) is the extra cost, in bits, of predicting with q
when the truth is p: cross-entropy minus entropy. It is never negative and zero only when q = p, but it is
<b>asymmetric</b>, so it is not a distance, and the direction you minimise changes the answer: forward KL covers,
reverse KL picks a mode. Language-model training uses it everywhere: as the leash in RLHF and as the loss in
distillation.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 15 (Entropy and Cross-Entropy). Code:
<code>code/m16_kl_divergence</code> (NumPy, PyTorch, transformers; about 10 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Definition and asymmetry",
        "segment": (8, 38),
        "figures": [{"t": 37.5, "caption": "KL(fair ‖ 90/10) = 0.74 bits, KL(90/10 ‖ fair) = 0.53 bits: the order "
                                           "matters."}],
        "body": [
            """<p>KL(p ‖ q) = Σ p(x) log₂(p(x)/q(x)) = H(p, q) − H(p): the cross-entropy of q on data from p, minus the
best possible, the entropy of p. It is ≥ 0, and 0 only if q = p (Gibbs' inequality).</p>""",
            '{fig0}',
            """<p>For p = fair coin, q = 90/10 coin: KL(p ‖ q) = 0.5 log₂(0.5/0.9) + 0.5 log₂(0.5/0.1) = 0.737 bits, and
indeed H(p) + 0.737 = 1.737 = the cross-entropy. Swapped, KL(q ‖ p) = 0.531 bits. A distance would be symmetric, so
KL is called a <i>divergence</i>.</p>""",
            """<div class="box key"><b class="t">Key idea</b>KL(p ‖ q) = extra bits for using q when the truth is p; ≥ 0
and asymmetric.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "H(p) = 1 bit and the cross-entropy H(p, q) = 1.737 bits. What is KL(p ‖ q)?",
             "answer": "0.737 bits.", "why": "Cross-entropy minus entropy.",
             "key": {"parts": [{"label": None, "value": 0.737, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "What is KL(p ‖ p)?",
             "answer": "0.", "why": "log(p/p) = 0 everywhere.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0.001, "unit": None}]}},
            {"kind": "tf", "q": "“KL(p ‖ q) = KL(q ‖ p) for any two distributions.”",
             "answer": "False.", "why": "Coins: 0.737 vs 0.531 bits.", "key": {"value": False}},
        ],
    },
    {
        "title": "Forward vs reverse KL",
        "segment": (38, 58),
        "figures": [{"t": 57.5, "caption": "One Gaussian fitted to two peaks: min KL(p ‖ q) covers both (std 2.06); min "
                                           "KL(q ‖ p) picks one peak (std 0.50)."}],
        "body": [
            """<p>Fit a single Gaussian q to p, an equal mixture of two narrow peaks at −2 and 2. Minimising the
<b>forward</b> KL(p ‖ q) punishes q for being small wherever p has mass, so q spreads to cover both peaks: mean 0,
std 2.06, which are exactly p's own mean and standard deviation (moment matching), with most of q's mass in the empty
middle. Minimising the <b>reverse</b> KL(q ‖ p) punishes q for putting mass where p has little, so q hugs one peak:
mean 2 (or −2), std 0.50.</p>""",
            '{fig0}',
            """<p>Maximum likelihood minimises forward KL from the data, which is why trained models spread probability
over everything plausible. Reverse KL appears in variational inference and in RL fine-tuning, where models become more
mode-seeking.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Forward KL covers (mass-covering); reverse KL seeks a mode
(zero-forcing).</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Two peaks at ±2, each with std 0.5. What is the standard deviation of the mixture? "
                                    "(two decimals)",
             "answer": "2.06.", "why": "√(2² + 0.5²) = √4.25.",
             "key": {"parts": [{"label": None, "value": 2.06, "tol": 0.01, "unit": None}]}},
            {"kind": "mc", "q": "Which fit puts a lot of probability where p has almost none?",
             "options": ["Minimising KL(p ‖ q)", "Minimising KL(q ‖ p)", "Both", "Neither"],
             "answer": "A.", "why": "Covering both peaks puts mass in the empty middle.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "KL between two language models",
        "segment": (58, 100),
        "figures": [{"t": 75.5, "caption": "Fine-tuned on Shakespeare: better on Shakespeare (3.39 → 2.70 nats), worse "
                                           "on modern English (3.68 → 4.26)."},
                    {"t": 91.5, "caption": "KL(fine-tuned ‖ GPT-2) per token: average 1.43 bits, spikes above 20 bits "
                                           "after line breaks."},
                    {"t": 99.5, "caption": "The other direction: 0.88 bits on the same text."}],
        "body": [
            """<p>A copy of GPT-2 fine-tuned on Shakespeare got better on held-out Shakespeare (loss 3.393 → 2.702 nats)
and worse on modern English it never saw (the narration of this course: 3.684 → 4.262). Comparing the two models'
next-token distributions at each position of a Shakespeare passage, KL(fine-tuned ‖ GPT-2) averages 1.43 bits
(median 0.38), with spikes above 20 bits just after line breaks, where the two models expect very different
continuations. On modern English it averages 0.99 bits.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The reverse direction on the same Shakespeare text is 0.88 bits: asymmetric on real models too.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Per-token KL shows where and how much a model's predictions
moved.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Mean KL(fine-tuned ‖ GPT-2) on the Shakespeare passage, in bits? (two decimals)",
             "answer": "1.43.", "why": "kl.py, 1,023 tokens.",
             "key": {"parts": [{"label": None, "value": 1.43, "tol": 0.01, "unit": None}]}},
            {"kind": "short", "q": "Why did the fine-tuned model get worse on modern English?",
             "answer": "Fine-tuning moved its predictions towards Shakespeare's style everywhere, so on text unlike "
                       "Shakespeare it now predicts worse (a form of forgetting).",
             "why": "Nothing kept it close to the original model."},
        ],
    },
    {
        "title": "Where LLMs use KL",
        "segment": (100, 137),
        "figures": [{"t": 115.0, "caption": "RLHF: reward minus a KL leash to the original model; distillation: "
                                            "minimise KL from teacher to student."},
                    {"t": 121.0, "caption": "KL between two models' predictions in two lines."}],
        "body": [
            """<p><b>RLHF</b> and related methods maximise reward − β · KL(policy ‖ original model): the KL term is a
leash that stops the model drifting far from its pretrained behaviour (and from collapsing to reward hacks), exactly the
kind of drift the fine-tune above showed. <b>Distillation</b> trains a small student to minimise KL(teacher ‖ student)
on the teacher's full next-token distributions, which carries more information than the single correct token.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>KL is the standard way to say "stay close to this model":
as a penalty in RL fine-tuning, as the loss in distillation.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Per-token KL between two models' next-token distributions.",
             "code": """lp = torch.log_softmax(logits_p, -1)
lq = torch.log_softmax(logits_q, -1)
kl_bits = (lp.exp() * (lp - lq)).sum(-1) / math.log(2)""",
             "answer": "kl.py: 1.43 bits per token on average for the fine-tuned model vs GPT-2 on Shakespeare.",
             "why": "Sum over the vocabulary at each position; divide by ln 2 for bits."},
        ],
    },
]
