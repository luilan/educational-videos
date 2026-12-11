"""Study guide content for Math for Machine Learning, Properly, episode 15: Entropy and Cross-Entropy.

Build:  python framework/study_guide.py math-ml m15 --video math-ml/media/videos/m15_scene/1080p60/EntropyVideo.mp4
Every number comes from code/m15_entropy/ent.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 15",
    "title": "Entropy and Cross-Entropy",
    "tagline": "Bits, surprise, and why prediction is compression",
    "duration": "2:07",
    "intro": """<p>An outcome of probability p carries −log₂ p bits of <b>surprise</b>; <b>entropy</b> is the average.
<b>Cross-entropy</b> is the average surprise when you predict with a model q but reality follows p, and it is never
below the entropy. On held-out Shakespeare, better models need fewer bits per character, from 6.02 for a uniform guess
to 1.86 for GPT-2, and since arithmetic coding turns probabilities into code lengths, a language model's loss is a
compression rate.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 12 (Maximum Likelihood). Code:
<code>code/m15_entropy</code> (NumPy, PyTorch, transformers; a few minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Surprise and entropy",
        "segment": (8, 35),
        "figures": [{"t": 34.5, "caption": "Entropy: fair coin 1 bit, 90/10 coin 0.47 bits, die 2.58 bits."}],
        "body": [
            """<p>An outcome with probability p has <b>surprise</b> −log₂ p bits: a certain outcome 0, a fair coin flip 1,
something with probability 1/8 three. <b>Entropy</b> H(p) = −Σ p(x) log₂ p(x) is the average surprise. A fair coin: 1
bit. A 90/10 coin: −(0.9 log₂ 0.9 + 0.1 log₂ 0.1) = 0.469 bits. A die: log₂ 6 = 2.585 bits. Entropy is largest for the
uniform distribution and zero for a certain one.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Entropy = the average number of bits needed to say what
happened, with the best possible code.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the surprise, in bits, of an outcome with probability 1/8?",
             "answer": "3.", "why": "−log₂(1/8).",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "What is the entropy of a fair 8-sided die, in bits?",
             "answer": "3.", "why": "log₂ 8.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "Entropy of a 90/10 coin, in bits? (three decimals)",
             "answer": "0.469.", "why": "−0.9 log₂ 0.9 − 0.1 log₂ 0.1 = 0.137 + 0.332.",
             "key": {"parts": [{"label": None, "value": 0.469, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Cross-entropy on real text",
        "segment": (35, 78),
        "figures": [{"t": 46.5, "caption": "Cross-entropy H(p, q) = −Σ p log₂ q is never below H(p)."},
                    {"t": 64.5, "caption": "Held-out Shakespeare, bits per character: uniform 6.02, letter frequencies "
                                           "4.83, previous character 3.58, previous two 2.98."},
                    {"t": 77.5, "caption": "GPT-2: 5.77 bits per token ÷ 3.09 characters per token = 1.86 bits per "
                                           "character."}],
        "body": [
            """<p>The <b>cross-entropy</b> H(p, q) = −Σ p(x) log₂ q(x) is the average surprise of a model q on data from
p. In practice we average −log₂ q(next) over a real text (episode 12's loss, in bits instead of nats). It is always
≥ H(p), with equality only when q = p; the gap is the KL divergence (episode 16).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On the held-out 10% of Tiny Shakespeare (111,540 characters): a uniform guess over 65 characters costs
log₂ 65 = 6.02 bits per character; letter frequencies 4.83; conditioning on the previous character 3.58; on the
previous two 2.98. GPT-2 small averages 5.77 bits per token; with 3.09 characters per token that is 1.86 bits per
character.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>More context, better predictions, fewer bits per
character.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model averages 4 bits per token on text with 4 characters per token. How many bits "
                                    "per character?",
             "answer": "1.", "why": "4 / 4.",
             "key": {"parts": [{"label": None, "value": 1, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "A loss of 2.0 nats per token is how many bits per token? (two decimals)",
             "answer": "2.89.", "why": "2.0 / ln 2.",
             "key": {"parts": [{"label": None, "value": 2.89, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“A model can achieve a cross-entropy lower than the true entropy of the data.”",
             "answer": "False.", "why": "H(p, q) ≥ H(p) for every q.", "key": {"value": False}},
        ],
    },
    {
        "title": "Prediction is compression",
        "segment": (78, 127),
        "figures": [{"t": 100.5, "caption": "Same text, bits per character: gzip 3.19, xz 2.94, bzip2 2.64, GPT-2 as a "
                                            "compressor 1.86."},
                    {"t": 117.5, "caption": "Bits from probabilities, or from a loss in nats."}],
        "body": [
            """<p><b>Arithmetic coding</b> turns any predictor into a compressor: a symbol the model gives probability p
costs about −log₂ p bits, so the file length is the model's cross-entropy on the text. Better prediction means a
shorter file, and the reverse: a good compressor implies a good predictor. On the same held-out text, gzip needs 3.19
bits per character, xz 2.94 and bzip2 2.64; GPT-2 driving an arithmetic coder would need 1.86. (A fair comparison would
also count the model itself, which the receiver needs too: GPT-2's weights are far bigger than this text.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>So a language model's loss is literally a compression rate, and every drop in loss is a shorter
description of text.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Cross-entropy in bits = code length with arithmetic coding:
lower loss, better compression.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many bytes would GPT-2 + arithmetic coding need for the 111,540 held-out "
                                    "characters at 1.864 bits per character? (nearest thousand)",
             "answer": "About 26,000.", "why": "111,540 × 1.864 / 8 = 25,989.",
             "key": {"parts": [{"label": None, "value": 26000, "tol": 500, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Bits per character from a model's probabilities.",
             "code": """bits = -np.log2(q[next_chars]).mean()
bits_per_token = loss_in_nats / np.log(2)
bits_per_char = bits_per_token * n_tokens / n_chars""",
             "answer": "ent.py: 1.864 bits per character for GPT-2.",
             "why": "Convert nats to bits, then spread the token bits over the characters."},
        ],
    },
]
