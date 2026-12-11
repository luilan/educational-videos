"""Study guide content for Math for Machine Learning, Properly, episode 12: Maximum Likelihood.

Build:  python framework/study_guide.py math-ml m12 --video math-ml/media/videos/m12_scene/1080p60/LikelihoodVideo.mp4
Every number comes from code/m12_maximum_likelihood/ml.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Math for Machine Learning, Properly",
    "label": "Episode 12",
    "title": "Maximum Likelihood",
    "tagline": "Training means making the data as probable as possible",
    "duration": "2:18",
    "intro": """<p><b>Maximum likelihood</b> chooses the parameters that make the observed data most probable. Taking logs
turns it into minimising the average negative log probability, which is the <b>cross-entropy loss</b> every language
model is trained with. For a character bigram model the maximum-likelihood answer is just counting, and gradient
descent on the cross-entropy finds the same probabilities. Its weakness is giving probability zero to anything
unseen.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 11 and the Foundations episodes on probability
and softmax. Code: <code>code/m12_maximum_likelihood</code> (NumPy, PyTorch, transformers; about a minute on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Likelihood",
        "segment": (8, 42),
        "figures": [{"t": 41.0, "caption": "7 heads in 10: L(p) = p⁷(1 − p)³ peaks at p = 0.7; L(0.7) = 0.00222 vs "
                                           "L(0.5) = 0.00098."}],
        "body": [
            """<p>The <b>likelihood</b> of parameters θ is the probability the model gives to the data actually observed,
viewed as a function of θ. For a coin with heads probability p, a particular sequence with 7 heads and 3 tails has
probability L(p) = p⁷(1 − p)³. Maximum likelihood picks the p that makes it largest.</p>""",
            '{fig0}',
            """<p>Setting the derivative of log L = 7 log p + 3 log(1 − p) to zero gives 7/p = 3/(1 − p), so p = 0.7: the
observed fraction. L(0.7) = 0.00222 is more than twice L(0.5) = 0.00098.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Maximum likelihood: choose the parameters under which what
you saw was most probable.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A coin gives 3 heads in 12 throws. What is the maximum-likelihood p? (two "
                                    "decimals)",
             "answer": "0.25.", "why": "The observed fraction 3/12.",
             "key": {"parts": [{"label": None, "value": 0.25, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "What is L(0.5) = 0.5¹⁰? (five decimals)",
             "answer": "0.00098.", "why": "1/1024.",
             "key": {"parts": [{"label": None, "value": 0.00098, "tol": 0.00001, "unit": None}]}},
        ],
    },
    {
        "title": "Log-likelihood = cross-entropy",
        "segment": (42, 57),
        "figures": [{"t": 56.5, "caption": "A product of probabilities becomes a sum of logs; its negative average is "
                                           "the cross-entropy loss."}],
        "body": [
            """<p>The probability of a long text is a product of many numbers below 1, which quickly rounds to zero in a
computer. The logarithm turns the product into a sum and doesn't move the maximum. Maximising Σ log p(x<sub>t</sub> |
context) is the same as minimising</p>""",
            """<p style="text-align:center"><b>loss = −(1/N) Σ<sub>t</sub> log p(x<sub>t</sub> | context)</b></p>""",
            """<p>which is the <b>cross-entropy</b> between the data and the model, the standard language-model loss.
Its exponential is the <b>perplexity</b>.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Minimising cross-entropy = maximum likelihood.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model gives the correct next tokens probabilities 0.5, 0.25 and 0.5. What is its "
                                    "average loss in nats? (three decimals)",
             "answer": "0.924.", "why": "−(ln 0.5 + ln 0.25 + ln 0.5)/3 = (0.693 + 1.386 + 0.693)/3.",
             "key": {"parts": [{"label": None, "value": 0.924, "tol": 0.001, "unit": None}]}},
            {"kind": "tf", "q": "“Taking the log changes which parameters maximise the likelihood.”",
             "answer": "False.", "why": "log is increasing, so the maximum is at the same place.", "key": {"value": False}},
        ],
    },
    {
        "title": "Counting vs gradient descent",
        "segment": (57, 90),
        "figures": [{"t": 72.5, "caption": "After 't': 'h' 34.1%, space 24.6%, 'o' 8.8%… by counting; loss 2.4519."},
                    {"t": 89.0, "caption": "Gradient descent on a 65×65 table of logits: loss 2.4520, the same "
                                           "probabilities within 2.6e-4."}],
        "body": [
            """<p>A character <b>bigram</b> model predicts the next character from the current one with a 65×65 table of
probabilities. For this model maximum likelihood has a closed form: P(b | a) = count(ab) / count(a). On a million pairs
of Tiny Shakespeare, the character after "t" is "h" 34.1% of the time, and the training loss is 2.4519 nats (the
uniform guess would be ln 65 = 4.17).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Training instead a 65×65 table of logits, with softmax and the cross-entropy loss, by gradient descent
(Adam, 3000 steps) reaches loss 2.4520 and the same probabilities within 2.6×10⁻⁴. Gradient descent on cross-entropy is
just a general way to compute the maximum-likelihood answer when there is no counting formula, as in a
transformer.</p>""",
            """<div class="box key"><b class="t">Key idea</b>For a table model, maximum likelihood = relative frequencies;
training with cross-entropy finds the same.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "'th' occurs 3,410 times and 't' 10,000 times. What is the maximum-likelihood "
                                    "P(h | t)? (three decimals)",
             "answer": "0.341.", "why": "3,410 / 10,000.",
             "key": {"parts": [{"label": None, "value": 0.341, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "What is the uniform guess's loss for 65 characters, in nats? (two decimals)",
             "answer": "4.17.", "why": "ln 65.",
             "key": {"parts": [{"label": None, "value": 4.17, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "The zero problem, and GPT-2",
        "segment": (90, 138),
        "figures": [{"t": 105.5, "caption": "187 held-out pairs never appear in training: probability 0, infinite loss. "
                                            "Add-one smoothing: 2.482."},
                    {"t": 118.5, "caption": "GPT-2's reported loss equals the average −log p of each real next token: "
                                            "4.128010."}],
        "body": [
            """<p>Maximum likelihood fits the training data exactly, including its gaps. 2,845 of the 4,225 possible
character pairs never occur in training, and 187 pairs of the held-out text are among them: the count model gives them
probability 0, and −log 0 makes the held-out loss infinite. Adding 1 to every count (Laplace smoothing) fixes it:
held-out loss 2.482, at the cost of a slightly worse training loss (2.4546 vs 2.4519). Episode 13 shows smoothing is a
prior.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>GPT-2 is trained the same way. On 512 tokens of Shakespeare its reported loss is 4.128010, and averaging
−log p of each real next token by hand gives 4.128010: the loss is the negative log-likelihood per token (perplexity
62.1).</p>""",
            """<div class="box key"><b class="t">Key idea</b>Pure maximum likelihood overfits rare events; smoothing or
priors keep unseen things possible.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With add-one smoothing, a pair seen 0 times after a character seen 935 times (65 "
                                    "possible next characters) gets what probability? (four decimals)",
             "answer": "0.001.", "why": "(0 + 1) / (935 + 65) = 1/1000.",
             "key": {"parts": [{"label": None, "value": 0.001, "tol": 0.0001, "unit": None}]}},
            {"kind": "number", "q": "GPT-2's loss is 4.128 nats per token. What is its perplexity? (one decimal)",
             "answer": "62.1.", "why": "e^4.128.",
             "key": {"parts": [{"label": None, "value": 62.1, "tol": 0.1, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Fit a bigram model by counting and by gradient descent.",
             "code": """P = counts / counts.sum(1, keepdims=True)
logp = torch.log_softmax(logits, 1)
loss = -(counts * logp).sum() / counts.sum()""",
             "answer": "ml.py: both reach loss 2.452 with probabilities within 2.6e-4.",
             "why": "Weighting each pair's log probability by its count averages over all training pairs."},
        ],
    },
]
