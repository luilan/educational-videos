"""Study guide content for The Frontier: Self-Improvement and Memory, episode 17: Does Self-Improvement Compound?

Build:  python framework/study_guide.py frontier x17
Paper numbers: arXiv 2612.14864 (9 Dec 2026). Our numbers: code/x17_does_self_improvement_compound (selftrain.py;
15 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 17",
    "title": "Does Self-Improvement Compound?",
    "tagline": "Three rounds of a model teaching itself",
    "duration": "2:21",
    "intro": """<p>A model that trains on its own correct answers can improve, but does each round help more than the
last? A meta-analysis posted on 9 December 2026 pools 55 studies and finds the opposite: each round adds less. We ran
three rounds of the same kind of loop on a small model. Accuracy on unseen problems went 53% → 81% → 90% → 87%: a big
first step, a smaller second one, then nothing. The reason is simple: a model can only learn from problems it can
already sometimes solve.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4 and 9 of this series (a model editing
itself; can it keep going?). Code: <code>code/x17_does_self_improvement_compound</code> (PyTorch, transformers; about
4 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "What the meta-analysis found",
        "segment": (7.7, 54.6),
        "figures": [{"t": 36.5, "caption": "55 studies, 720 runs: +6.2 accuracy points on average, but 13% of runs end "
                                           "worse (arXiv 2612.14864, preprint)."},
                    {"t": 54.0, "caption": "Total improvement after rounds 1, 2, 3: 0.23, 0.30, 0.33 (log odds ratio): "
                                           "each round adds less."}],
        "body": [
            """<p>Garrido-Merchán's <i>Recursive Self-Improvement of Large Language Models: A Meta-Analysis</i> (arXiv
2612.14864, 9 Dec 2026, a preprint) reviews loops in which a model's weights are updated on its own outputs, on
verifiable maths and coding benchmarks (GSM8K, MATH, HumanEval and similar). It combines 55 studies and 720 runs. On
average the loops help: +6.2 accuracy points. But results vary a lot, and 13% of runs end below their starting
accuracy.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The effect is measured as a <b>log odds ratio</b> (how much the odds of a correct answer grow). Pooled
over studies that report several rounds, the total improvement is 0.23 after round 1, 0.30 after round 2 and 0.33 after
round 3: increments of 0.23, 0.07 and 0.03. No acceleration. The paper's own caveats: the effects are before/after
comparisons without control arms, data were extracted by language-model agents, and the protocol was not registered in
advance.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Across 55 studies, self-improvement loops help on average,
but each extra round adds less.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The pooled total log odds ratio is 0.30 after round 2 and 0.33 after round 3. What "
                                    "did round 3 add?",
             "answer": "0.03.", "why": "0.33 − 0.30.",
             "key": {"parts": [{"label": None, "value": 0.03, "tol": 0.001, "unit": None}]}},
            {"kind": "number", "q": "What share of the runs in the meta-analysis ended worse than they started, in "
                                    "percent?",
             "answer": "13%.", "why": "From the abstract of arXiv 2612.14864.",
             "key": {"parts": [{"label": None, "value": 13, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "Our three rounds",
        "segment": (54.6, 89.9),
        "figures": [{"t": 72.5, "caption": "The loop: sample 4 answers per problem, keep the right final numbers, "
                                           "fine-tune, test on unseen problems."},
                    {"t": 89.5, "caption": "Held-out accuracy 53.3% → 81.3% → 90.0% → 87.3%: +28.0, +8.7, −2.7 points."}],
        "body": [
            """<p>Qwen2.5-0.5B-Instruct solves generated arithmetic word problems (two or three steps) and must end with
"Answer: N". Each round it answers each of 240 training problems four times; answers with the right final number are
kept; a fresh LoRA adapter is trained on all answers kept so far. This is rejection-sampling self-training, the idea
behind STaR. Accuracy is measured on 150 problems it never trains on.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Results: 53.3% at the start, 81.3% after round 1 (+28.0 points), 90.0% after round 2 (+8.7), 87.3% after
round 3 (−2.7). With 150 test problems one standard error is about 2.5–4 points, so the last change is within noise:
in effect, no further gain.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Our small loop has the same shape: big, smaller,
nothing.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Accuracy went from 81.3% to 90.0% in round 2. How many points did it gain? (one "
                                    "decimal)",
             "answer": "8.7.", "why": "90.0 − 81.3.",
             "key": {"parts": [{"label": None, "value": 8.7, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "On 150 problems at 87% accuracy, what is one standard error in points? (one "
                                    "decimal)",
             "answer": "About 2.7.", "why": "√(0.87 × 0.13 / 150) = 0.027.",
             "key": {"parts": [{"label": None, "value": 2.7, "tol": 0.1, "unit": None}]}},
        ],
    },
    {
        "title": "Why it stops, and a fair start",
        "segment": (89.9, 141.5),
        "figures": [{"t": 107.5, "caption": "Training problems solved at least once: 68.8%, 93.3%, 98.8%; a kept answer "
                                            "with the right number and muddled words."},
                    {"t": 125.0, "caption": "First attempt without a worked example: 0% → 59.5%, mostly from learning "
                                            "the answer format."},
                    {"t": 132.0, "caption": "The loop in five lines."}],
        "body": [
            """<p>A model can only learn from problems it can already sometimes solve. The share of training problems it
solved at least once in four tries rose from 68.8% to 93.3% to 98.8%: by round 3 there were almost no new problems to
learn from. The filter also checks only the final number, so some kept answers have muddled reasoning (one said
"pieces of candy" for cards). The answers also grew longer, from 92 to 206 characters on average.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>A warning from our first attempt: without an example of the answer format and with a 96-token limit,
the base model scored 0%, because its long answers were cut off before "Answer:". Round 1 then reached 59.5%, which
looked like a huge self-improvement but was mostly the model learning the format. Measured fairly, the start was
53.3%. Whenever a paper reports a big jump, check that the starting point was measured under the same conditions.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Self-training is limited by what the model can already
sometimes do, and big early gains can come from fixing format rather than skill.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why can't rejection-sampling self-training teach a model to solve problems it never "
                                   "solves in any of its samples?",
             "answer": "Only correct samples are kept, so problems it never solves contribute no training data.",
             "why": "The loop amplifies abilities the model already has."},
            {"kind": "tf", "q": "“Every answer kept by the filter has correct reasoning.”",
             "answer": "False.", "why": "Only the final number is checked.", "key": {"value": False}},
            {"kind": "code", "q": "<b>Try it yourself.</b> One round of rejection-sampling self-training.",
             "code": """answers = model.sample(train_problems, k=4)
kept = [a for a in answers if final_number(a) == truth(a)]
model = finetune(base, all_kept + kept)
print(accuracy(model, test_problems))""",
             "answer": "selftrain.py: 53.3% → 81.3% after the first round.",
             "why": "Always measure on problems the model never trains on."},
        ],
    },
]
