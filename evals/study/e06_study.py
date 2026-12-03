"""Study guide content for Evaluating LLMs, Hands-On, episode 6: Contamination.

Build:  python framework/study_guide.py evals e06
Every number comes from code/e06_contamination (contamination.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 6",
    "title": "Contamination",
    "tagline": "When the test questions were in the training data",
    "duration": "1:49",
    "intro": """<p>We leaked half of our benchmark into Qwen's training data on purpose. After three epochs the clean
questions score 61% and the leaked ones 77%: sixteen points of memory. Renaming the people and objects keeps the
advantage; changing the numbers removes most of it (67%). Without looking at answers, the leaked questions also look
more familiar to the model: a leaked question beats a clean one 85% of the time by average log-probability (79% with
Min-K% Prob), against 48% before training.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–2 and How LLMs Work on training. Code:
<code>code/e06_contamination</code> (Python with PyTorch and transformers; about 25 minutes on a CPU, 16 GB of memory).</div>""",
}

CONCEPTS = [
    {
        "title": "A leak on purpose",
        "segment": (7.7, 46.6),
        "figures": [{"t": 15.5, "caption": "Test questions in the training data: the score measures memory, not skill."},
                    {"t": 28.6, "caption": "100 questions with answers leaked into fine-tuning, mixed with 300 paragraphs; 100 "
                                           "stay clean."},
                    {"t": 46.4, "caption": "After 3 epochs: clean 61%, leaked 77%; +16 points from memory."}],
        "body": [
            """<p>Large models are trained on huge web crawls, and benchmark questions published on the web can end up in
the training data. This is <b>contamination</b>. A contaminated score measures, in part, what the model remembers.
To see the size of the effect we cause it ourselves: Qwen2.5-0.5B is fine-tuned on 100 of our 200 questions with their
answers, mixed into 300 paragraphs of ordinary text; the other 100 stay clean.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>Before training both halves score almost nothing in this plain “Question: / Answer:” format, because the
model explains instead of answering. Training also teaches it the format, so clean questions rise to 61%. Leaked
questions reach 77%. The comparison that measures contamination is leaked against clean after the same training, not
before against after.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Measure contamination by comparing seen and unseen questions
under identical training.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does the clean half also improve after training?",
             "answer": "Training on “Question: … / Answer: n” teaches the model to answer with a number in that format, "
                       "which helps every question.",
             "why": "Format learning and memorisation both raise scores; only the leaked-minus-clean gap is memory."},
        ],
    },
    {
        "title": "Rewritten questions",
        "segment": (47.1, 64.5),
        "figures": [{"t": 55.6, "caption": "New names and objects, same numbers: still 77%."},
                    {"t": 64.3, "caption": "Same words, new numbers: 67%, most of the way back to the clean 61%."}],
        "body": [
            """<p>A memorised answer can survive a light rewrite. With new names and objects but the same numbers, leaked
questions still score 77%: what the model memorised was the numbers and their answer, not the story around them.</p>""",
            "{fig0}",
            """<p>With the same words but new numbers (and so a new answer), the score drops to 67%, most of the way back
to the clean 61%. Comparing a benchmark with versions whose numbers or details are changed is a practical test for
contamination: a model that reasons does about as well on both.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Test on rewritten versions that change what memory would rely
on.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many of the 16 points of the leak does changing the numbers remove (77% → 67%)?",
             "answer": "10.", "why": "77 − 67 = 10; the remaining 6 points above clean may be partial memory or noise.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "Detecting familiarity",
        "segment": (65.0, 107.5),
        "figures": [{"t": 80.0, "caption": "Average log-probability of the question: leaked beats clean 85% of the time; before "
                                           "training 48%."},
                    {"t": 88.7, "caption": "AUC by epoch: average log-probability 48→71→85%, Min-K% 46→70→79%."},
                    {"t": 100.5, "caption": "Keep test sets out of training, test rewritten versions, measure familiarity."},
                    {"t": 103.4, "caption": "How familiar a question looks, in code."}],
        "body": [
            """<p>Without the answers, can we tell which questions leaked? A model assigns higher probability to text it
has seen. We score each question by the average log-probability of its tokens and ask how often a leaked question
scores higher than a clean one: the <b>AUC</b> (50% = no information). After three epochs it is 85%; before training,
48%.</p>""",
            "{fig0}",
            """<p><b>Min-K% Prob</b> (Shi et al., 2023) averages only the least likely 20% of tokens, on the idea that
unseen text contains a few very surprising tokens. Here it reaches 79%, a little below the plain average. Detection
methods are statistical: they rank questions by suspicion, they do not prove a leak.</p>""",
            "{fig1}",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>Familiarity is evidence of contamination, not proof; combine it
with rewritten versions.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Familiarity scores.",
             "code": """lp = token_logprobs(model, "Question: " + question)    # one log-probability per token
familiarity = lp.mean()                                # higher = looks more familiar
min_k = lp.sort().values[: len(lp) // 5].mean()         # Min-K%: the least likely fifth only""",
             "answer": "contamination.py computes both for all 200 questions before and after training.",
             "why": "Try k = 10% and 50%: which separates leaked and clean best?"},
        ],
    },
]
