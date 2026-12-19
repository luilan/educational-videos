"""Study guide content for Train Your Own LLM, episode 10: Measuring It Honestly.

Build:  python framework/study_guide.py train-llm t10
Every number comes from code/t10_measuring (measure.json, measure_t06model.json, details.json) or the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 10",
    "title": "Measuring It Honestly",
    "tagline": "Why one number is never enough",
    "duration": "2:27",
    "intro": """<p>A test loss of 1.36 means little on its own. We compare our one-day model with GPT-2 small on the same
300 unseen stories, measured per character so that different tokenizers share one denominator: 0.43 bits per character
against 0.87. Then a grammar test of 240 minimal pairs shows what the loss hides: GPT-2 gets them all, ours 96%, with
mistakes on rare words and plural subjects.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4 (tokenizer) and 9 (the big run); the Evals
series covers error bars in depth. Code: <code>code/t10_measuring</code> (about 20 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Perplexity and loss per character",
        "segment": (7.7, 48.4),
        "figures": [{"t": 32.5, "caption": "Perplexity = e^(loss per token): e^1.19 = 3.3 on the 300 test stories."},
                    {"t": 47.5, "caption": "The same sentence is 9 GPT-2 tokens and 10 of ours; dividing by characters "
                                           "makes the losses comparable."}],
        "body": [
            """<p>Loss is the average cross-entropy per token, in nats. Its exponential, the <b>perplexity</b>, is easier
to picture: on 300 whole test stories our model's loss is 1.19 nats per token, a perplexity of e^1.19 = 3.3, as
uncertain as a fair choice between about three tokens at every step. (The 1.36 of episode 9 is measured on random
256-token windows, which often begin mid-story or run into the next one, so it is higher.)</p>""",
            '{fig0}',
            """<p>Per-token numbers cannot be compared across models with different tokenizers: GPT-2 has 50,257 pieces,
ours 4,096, so the same text becomes a different number of tokens. Dividing the total loss of each story by its number
of characters gives every model the same denominator. On these stories the two tokenizers happen to be close (4.00 and
4.06 characters per token), but rarer words split very differently. One bit per character = ln 2 = 0.693 nats per
character.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Compare language models on loss per character (or per byte),
never on per-token loss or perplexity with different tokenizers.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model's loss is 1.19 nats per token at 4.00 characters per token. What is its "
                                    "loss in bits per character? (two decimals)",
             "answer": "0.43.", "why": "1.19 / 4.00 = 0.2975 nats per character; / ln 2 = 0.429 bits.",
             "key": {"parts": [{"label": None, "value": 0.43, "tol": 0.005, "unit": None}]}},
            {"kind": "number", "q": "What is the perplexity of a model with loss 1.36 nats per token? (one decimal)",
             "answer": "3.9.", "why": "e^1.36 = 3.90.",
             "key": {"parts": [{"label": None, "value": 3.9, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“Model A has perplexity 20 with a 50k-token vocabulary and model B 25 with a 4k "
                                "vocabulary, so A is better.”",
             "answer": "False.", "why": "Different tokenizers: the numbers are per different units. Compare per "
                                       "character.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Beating GPT-2, and why it does not count",
        "segment": (48.4, 79.2),
        "figures": [{"t": 66.5, "caption": "Bits per character: ours 0.43, GPT-2 small 0.87, our episode 6 model "
                                           "0.69."},
                    {"t": 78.5, "caption": "GPT-2 never saw TinyStories; ours was trained on it."}],
        "body": [
            """<p>On the same 300 stories our one-day model needs 0.43 bits per character, GPT-2 small (124 million
parameters) 0.87, and our 44-minute model of episode 6 0.69. A day of training cut the bits per character by 38%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>That does not make our model better than GPT-2. GPT-2 learned from a broad slice of the web and has
never seen a TinyStories story; ours was trained on 254 million tokens of exactly this kind of text and is tested on
more of it. The comparison says the test set is our home ground.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A benchmark result is only meaningful together with what each
model was trained on.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "By what percentage did bits per character fall from the episode 6 model (0.690) to "
                                    "the one-day model (0.429)? (nearest whole number)",
             "answer": "38%.", "why": "(0.690 − 0.429) / 0.690 = 0.378.",
             "key": {"parts": [{"label": None, "value": 38, "tol": 0.6, "unit": "%"}]}},
            {"kind": "tf", "q": "“Our model has lower loss than GPT-2 on TinyStories, so it would also beat GPT-2 on "
                                "news articles.”",
             "answer": "False.", "why": "It has only seen simple children's stories; on other text it would do far "
                                       "worse.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "A grammar test, its mistakes and its error bars",
        "segment": (79.2, 138.6),
        "figures": [{"t": 94.5, "caption": "Minimal pairs: a correct and a wrong sentence that differ in one place."},
                    {"t": 110.5, "caption": "GPT-2 100%; ours 96% (agreement 92%, a/an 93%); the episode 6 model 70% on "
                                            "agreement."},
                    {"t": 122.0, "caption": "Failures: “a owl”, “a umbrella”, “the little cats sings”."},
                    {"t": 133.0, "caption": "± one standard error with 60 pairs: 92 ± 4 and 93 ± 3 overlap; 70 ± 6 is "
                                            "clearly lower."}],
        "body": [
            """<p>Loss averages over everything, so it hides specific skills. A <b>minimal pair</b> is a correct and a
wrong sentence that differ in one place (“The little bird plays” / “play”). The model passes if the correct sentence has
the lower total loss; no generation is needed. We built 240 pairs, 60 of each kind: subject-verb agreement, he/she after
a named girl or boy, a/an, and past tense after “Yesterday”.</p>""",
            '{fig0}',
            """<p>GPT-2 gets all 240 right. Ours gets 96%: all pronoun and past-tense pairs, 92% of agreement and 93% of
a/an pairs. The episode 6 model managed only 70% on agreement. Our model's mistakes are rare words (“a owl”, “a
umbrella”) and plural subjects (“the little cats sings”), which simple stories use less often.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<p>With 60 pairs, a score p has a standard error of √(p(1 − p)/60): about 3.5 points at 92% and 5.9 points
at 70%. So 92% against 93% is no difference at all, while 70% against 92% is more than three combined standard errors
apart.</p>""",
            '{fig3}',
            """<div class="box key"><b class="t">Key idea</b>Targeted tests show what an average hides, and every score
needs an error bar.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the standard error, in percentage points, of a 92% score on 60 pairs? "
                                    "(one decimal)",
             "answer": "3.5.", "why": "√(0.92 × 0.08 / 60) = 0.035.",
             "key": {"parts": [{"label": None, "value": 3.5, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "How many of the 240 pairs did our model get wrong at 96.25%?",
             "answer": "9.", "why": "240 × 0.0375 = 9 (5 agreement, 4 a/an).",
             "key": {"parts": [{"label": None, "value": 9, "tol": 0, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Score a minimal pair.",
             "code": """def score(text):
    x = torch.tensor([[EOT] + tk.encode(text).ids])
    logits, _ = model(x[:, :-1])
    return F.cross_entropy(logits[0], x[0, 1:], reduction="sum")
passed = score(good) < score(bad)""",
             "answer": "measure.py: ours 96% (231 of 240), GPT-2 100%.",
             "why": "Both sentences of a pair have the same length in words, so comparing total loss is fair."},
        ],
    },
]
