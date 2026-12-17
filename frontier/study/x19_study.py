"""Study guide content for The Frontier: Self-Improvement and Memory, episode 19: Strategies That Rise and Fall.

Build:  python framework/study_guide.py frontier x19
Paper numbers: arXiv 2612.07676 (4/9 Dec 2026). Our numbers: code/x19_strategies_that_rise_and_fall (strategies.py;
17 Dec 2026), from episode 17's samples.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 19",
    "title": "Strategies That Rise and Fall",
    "tagline": "What a model learns to do while it trains itself",
    "duration": "2:06",
    "intro": """<p>Self-training changes how a model answers, not only how often it is right. A December 2026 paper
watched a maths model's use of code rise to nearly 90% of answers and then fall while accuracy kept rising, and saw one
long run turn unstable. In our own run from episode 17, long, LaTeX-heavy answers took over because early on they were
right more often, and short answers almost vanished even after they became at least as accurate. Selecting for correct
answers also selects a style.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 17 (Does Self-Improvement Compound?). Code:
<code>code/x19_strategies_that_rise_and_fall</code> (plain Python; reads episode 17's samples; seconds).</div>""",
}

CONCEPTS = [
    {
        "title": "Code that rises and falls",
        "segment": (7.7, 52.2),
        "figures": [{"t": 18.0, "caption": "Self-training can change the answer style, for example from plain answers to "
                                           "code (illustration)."},
                    {"t": 39.0, "caption": "The paper: accuracy 31.1% → 67.8%; answers with Python code 40% → 86–90% "
                                           "around rounds 5–6, then down 19–29 points."},
                    {"t": 51.5, "caption": "One run, round 16 → 17: tool use 89.2% → 95.0%, accuracy 73.0% → 67.7%."}],
        "body": [
            """<p>Lu, Wang and Han's <i>Minimalist Recursive Self-Improvement</i> (arXiv 2612.07676, 4 Dec 2026, v2 9 Dec;
a preprint) trains Qwen2.5-Math-1.5B with reinforcement learning (Dr. GRPO with LoRA), rewarded 1 for a verified right
answer and 0 otherwise, with no warm-up, distillation or reward model. On their main test set accuracy rises from 31.1%
to 67.8% after 15 rounds.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>They track a <b>strategy</b>: answers containing a Python code block. It rises from 40.3% to a peak of
85.5–89.6% around rounds 5–6 (three seeds), then falls by 19–29 points while accuracy keeps rising. A shuffled-reward
control shows the rise is driven by the real rewards. Pushed further in one run with a code tool, the model became
unstable between rounds 16 and 17: tool use rose from 89.2% to 95.0% while accuracy fell from 73.0% to 67.7%, which the
authors call "an empirical late-stage stability boundary" (a single seed).</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>A strategy can spread because it helps, then recede once the
model no longer needs it so much; long runs can become unstable.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In the paper, accuracy rose from 31.1% to 67.8%. How many points is that? (one "
                                    "decimal)",
             "answer": "36.7.", "why": "67.8 − 31.1.",
             "key": {"parts": [{"label": None, "value": 36.7, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“In the paper, the share of answers with code kept rising for as long as accuracy "
                                "rose.”",
             "answer": "False.", "why": "It peaked around rounds 5–6 and then fell while accuracy kept rising.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Our run: a style takes over",
        "segment": (52.2, 98.5),
        "figures": [{"t": 70.0, "caption": "Share of sampled answers: short ones 49% → 19% → 8%; LaTeX 11% → 44%; bold "
                                           "2% → 19%; mean length 118 → 214 characters."},
                    {"t": 83.5, "caption": "Same problems, base model: long answers right 38% of the time, short ones 20%."},
                    {"t": 98.0, "caption": "After round 2: short 86% vs long 71% on 49 problems, but only 8% of answers "
                                           "were short."}],
        "body": [
            """<p>We classified the 960 sampled answers of each round of episode 17's self-training. Short answers (under
60 characters, like the worked example in the prompt) fell from 49.2% to 18.6% to 8.0%; answers with LaTeX maths rose
from 11.1% to 43.6%; bold markdown appeared (1.8% → 18.6%); the mean length went from 118 to 214 characters.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Why? The filter keeps right answers whatever their style. To compare fairly we use only problems that
got both a short and a long answer in that round, so easier problems don't bias the comparison. For the base model,
long answers were right 38.4% of the time and short ones 19.5% (142 problems), so long answers filled the training
data. After round 1: 67.8% vs 59.3% (86 problems). After round 2 it had flipped, 71.1% vs 85.7% in favour of short
answers, but on only 49 problems (noisy), and almost no short answers were left.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Selecting for correct answers also selects whatever style
went with them early on, and it gets locked in.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Mean answer length went from 118 to 214 characters. By what factor? (two decimals)",
             "answer": "1.81.", "why": "214 / 118.",
             "key": {"parts": [{"label": None, "value": 1.81, "tol": 0.01, "unit": None}]}},
            {"kind": "short", "q": "Why compare short and long answers only on problems that received both?",
             "answer": "Otherwise a style could look better just because it was used more on easy problems.",
             "why": "Pairing within problems removes problem difficulty from the comparison."},
        ],
    },
    {
        "title": "What to watch",
        "segment": (98.5, 125.7),
        "figures": [{"t": 108.5, "caption": "Selecting correct answers selects a style; watch the behaviour, not only "
                                            "the score."},
                    {"t": 116.0, "caption": "Label each answer's style and compare on the same problems."}],
        "body": [
            """<p>Self-improvement loops reward outcomes, not methods, so they also amplify whatever habits happened to
come with early successes: code, LaTeX, length, formatting. Those habits can help, stop mattering, or start to hurt,
and a single accuracy number won't show which. Track what the model actually does each round.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Measure behaviour as well as score when a model trains
itself.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Compare two answer styles on the same problems.",
             "code": """both = [p for p in problems if has_compact[p] and has_long[p]]
acc_compact = mean(accuracy(p, "compact") for p in both)
acc_long = mean(accuracy(p, "long") for p in both)""",
             "answer": "strategies.py: 19.5% vs 38.4% for the base model's samples.",
             "why": "Averaging per problem first gives each problem equal weight."},
        ],
    },
]
