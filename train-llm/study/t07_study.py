"""Study guide content for Train Your Own LLM, episode 7: When Training Goes Wrong.

Build:  python framework/study_guide.py train-llm t07
Every number comes from code/t07_when_training_goes_wrong (run_<name>.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 7",
    "title": "When Training Goes Wrong",
    "tagline": "Five ways to break a run, and how to spot each one",
    "duration": "2:00",
    "intro": """<p>We broke our training run on purpose in five ways and compared each with a healthy run after 600
steps. A learning rate ten times too high barely hurt (clipping absorbed it), fifty times too high stalled training, no
warmup or clipping left the run on a plateau, a bad initialisation started at a loss of 68, and a data bug produced a
perfect training loss with a test loss worse than random. Each failure leaves a recognisable signature.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 6. Code: <code>code/t07_when_training_goes_wrong</code>
(about 80 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Learning rate, warmup and clipping",
        "segment": (7.7, 55.5),
        "figures": [{"t": 28.0, "caption": "The healthy run: test loss 3.09 after 600 steps."},
                    {"t": 42.5, "caption": "Learning rate ×10: 3.14 (absorbed). ×50: stalls at 4.72, gradient spikes up "
                                           "to 65."},
                    {"t": 55.0, "caption": "No warmup, no clipping: a plunge, a plateau around 6, and 3.95 after 600 "
                                           "steps."}],
        "body": [
            """<p>The healthy run (learning rate 6e-4, 100 warmup steps, gradients clipped at norm 1) reached a test loss
of 3.09 after 600 steps. With the learning rate ×10 it reached 3.14: AdamW normalises step sizes and clipping caps the
gradient, so a moderately high rate is forgiven. At ×50 training stalls (4.72) and gradient norms spike to 65.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>With ×5 and neither warmup nor clipping, the loss plunged from 8.40 to 6.11 in four steps, then sat on a
plateau around 6, and ended at 3.95. Large early updates, while Adam's averages are still unreliable, push the model
into a poor region it then escapes only slowly. Warmup prevents exactly that.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>A loss that is stuck high with large gradient norms
usually means the learning rate is too high; warmup and clipping widen the safe range.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How much worse (in loss) was the ×10 learning rate than the healthy run after 600 "
                                    "steps? (two decimals)",
             "answer": "0.05.", "why": "3.14 − 3.09.",
             "key": {"parts": [{"label": None, "value": 0.05, "tol": 0.005, "unit": None}]}},
            {"kind": "mc", "q": "What does learning-rate warmup protect against?",
             "options": ["Overfitting at the end", "Large, badly aimed updates at the very start",
                         "Running out of memory", "Slow data loading"],
             "answer": "B.", "why": "Early on, gradients and Adam's averages are unreliable.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Bad initialisation and data bugs",
        "segment": (55.5, 86.8),
        "figures": [{"t": 71.0, "caption": "Weights 50× too large: first loss 67.8, gradients up to 571,447, still 13.3 "
                                           "after 600 steps."},
                    {"t": 86.5, "caption": "Targets not shifted: training loss 0.0015, test loss 19.8."}],
        "body": [
            """<p>With every weight matrix drawn with standard deviation 1 instead of 0.02, the logits are huge and
confidently wrong: the first loss was 67.8 instead of 8.40, gradient norms reached 571,447, and after 600 steps the
loss was still 13.3. Episode 6's first check (starting loss ≈ ln V = 8.32) flags this immediately.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>A one-character data bug, targets = inputs instead of inputs shifted by one, teaches the model to copy the
token it already sees. Training loss fell to 0.0015, which looks perfect; the test loss, which uses correct targets,
rose to 19.8, worse than random guessing.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A training loss that is too good to be true, with a test
loss that disagrees, usually means a bug or a leak.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times larger than expected was the bad run's first loss? (67.8 / 8.40, one "
                                    "decimal)",
             "answer": "8.1.", "why": "67.8 / 8.40 = 8.07.",
             "key": {"parts": [{"label": None, "value": 8.1, "tol": 0.05, "unit": None}]}},
            {"kind": "short", "q": "Why does the unshifted-target bug make the training loss almost zero?",
             "answer": "The target is the token the model is given as input, so it only has to copy it, which is trivial.",
             "why": "Nothing about the next token is learned."},
        ],
    },
    {
        "title": "Reading the signals",
        "segment": (86.8, 120.1),
        "figures": [{"t": 103.0, "caption": "Starting loss → initialisation; stuck high with big gradients → learning rate; "
                                            "training ≪ test → bug, leak or overfitting."},
                    {"t": 111.5, "caption": "Three cheap checks in code."}],
        "body": [
            """<p>A short diagnosis table: a starting loss far from ln V points to initialisation; a loss stuck high with
large or spiky gradient norms points to the learning rate (or missing warmup or clipping); a training loss far below the
test loss points to a bug, data leakage or overfitting. Logging the starting loss, the gradient norm and both losses
side by side costs almost nothing and catches all five failures here.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The three cheap checks.",
             "code": """assert abs(first_loss - math.log(vocab)) < 0.5
grad_norm = clip_grad_norm_(model.parameters(), 1.0)
print(f"train {train_loss:.3f}  test {test_loss:.3f}  grad {grad_norm:.2f}")""",
             "answer": "The bad-init run fails the assert at step 0; the bug run shows train 0.0015 vs test 19.8.",
             "why": "Each check targets a different failure."},
        ],
    },
]
