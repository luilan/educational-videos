"""Study guide content for Train Your Own LLM, episode 6: The First Training Run.

Build:  python framework/study_guide.py train-llm t06
Every number comes from code/t06_first_run (run_overfit.json, run_first.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 6",
    "title": "The First Training Run",
    "tagline": "Three sanity checks, then forty-four minutes of learning",
    "duration": "2:13",
    "intro": """<p>Before an expensive run, check that training can work: the starting loss should match random
guessing, and the model should be able to memorise a single batch. Then our first real run: a 12-million-parameter
model trained for 44 minutes goes from random words to short, mostly grammatical stories, with test loss falling from
8.4 to 2.1.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4–5. Code: <code>code/t06_first_run</code> and
the trainer <code>code/tinyllm/train.py</code> (about 50 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Sanity checks",
        "segment": (7.7, 51.1),
        "figures": [{"t": 29.5, "caption": "Random guessing over 4,096 tokens gives ln 4096 = 8.32; we start at 8.40."},
                    {"t": 50.5, "caption": "Overfitting one batch: its loss → 0.0004 while the test loss rises to 9.5."}],
        "body": [
            """<p><b>Starting loss.</b> A freshly initialised model should spread its probability almost evenly over the
vocabulary, giving a cross-entropy of ln V. With V = 4,096 that is 8.32; our model starts at 8.40. A much larger value
would point to bad initialisation or a bug in the loss.</p>""",
            """<p><b>Overfit one batch.</b> Train on the same 16 sequences over and over. A working model and training
loop must drive that loss to nearly zero: ours went from 8.40 to 0.016 in 60 steps and 0.0004 after 300. If it can't,
something is broken before any question of generalisation arises. Meanwhile the test loss rose from 8.4 to 9.5: the
model memorised those 16 sequences and got worse at everything else.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Check the starting loss and that one batch can be memorised
before trusting a long run.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What starting loss do you expect for a random model with a vocabulary of 50,257? (two "
                                    "decimals)",
             "answer": "10.82.", "why": "ln 50,257.",
             "key": {"parts": [{"label": None, "value": 10.82, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“If a model can memorise one batch, the training run will generalise well.”",
             "answer": "False.", "why": "It only shows the model and loop can learn; the overfit run's test loss got worse.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The first real run",
        "segment": (51.1, 103.5),
        "figures": [{"t": 67.5, "caption": "12.3M parameters, AdamW with warmup and cosine decay, 3,000 steps, 44 minutes."},
                    {"t": 79.0, "caption": "Test loss 8.40 → 3.12 (step 500) → 2.68 (1,000) → 2.11 (3,000)."},
                    {"t": 103.0, "caption": "Step 3,000: a real story with small slips."}],
        "body": [
            """<p>Width 384, 6 layers, 12.3M parameters; AdamW with the learning rate warmed up linearly over 100 steps,
then decayed along a cosine to 10% of its peak; gradients clipped to norm 1. 3,000 steps of 16 × 256 tokens: 12.3M
tokens in 44 minutes, 2% of our data.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The test loss falls fast, then slowly: 3.12 after 500 steps, 2.68 after 1,000, 2.11 after 3,000. Samples
follow it: random words at step 0; story-like but broken sentences at step 250 ("little boy named Tim. Tim and went to
go outside."); mostly correct grammar by step 500; and at step 3,000 a coherent opening ("in a nice little house,
there lived a kind girl named Sue…") with small slips ("Sue was very adventurous girl").</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Most of the loss drops early; the long tail is where
grammar and coherence improve.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many tokens did the run see? (3,000 steps × 16 × 256, in millions, two decimals)",
             "answer": "12.29.", "why": "12,288,000.",
             "key": {"parts": [{"label": None, "value": 12.29, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "What share of the 546M training tokens is that, in percent? (one decimal)",
             "answer": "About 2.3%.", "why": "12.29 / 546.0.",
             "key": {"parts": [{"label": None, "value": 2.3, "tol": 0.05, "unit": "%"}]}},
        ],
    },
    {
        "title": "Watching the gradients, and the code",
        "segment": (103.5, 133.4),
        "figures": [{"t": 116.0, "caption": "Gradient size before clipping hovers around 1: clipping is active on many "
                                            "steps."},
                    {"t": 125.0, "caption": "One training step."}],
        "body": [
            """<p>The gradient norm (the size of the whole gradient vector) is a cheap health signal. Here it settles
around 1.0–1.2 after warmup, so the clip at 1.0 shrinks many updates: harmless, but it shows the learning rate and
clipping interact. Episode 7 breaks these settings on purpose.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The overfit-one-batch check.",
             "code": """x = next_batch()                 # keep this one batch
for step in range(300):
    _, loss = model(x[:, :-1], x[:, 1:])
    opt.zero_grad(); loss.backward(); opt.step()
print(loss.item())                # should be close to 0""",
             "answer": "Our model: 0.0004 after 300 steps.",
             "why": "Fails only if the model, loss or optimiser is broken."},
        ],
    },
]
