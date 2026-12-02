"""Study guide content for The Frontier: Self-Improvement and Memory, episode 13: A Memory That Learns While It Runs.

Build:  python framework/study_guide.py frontier x13
Every number comes from code/x13_a_memory_that_learns_while_it_runs (neural_memory.py, tune.py; 2026-12-02).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 13",
    "title": "A Memory That Learns While It Runs",
    "tagline": "Write by surprise, not by appending",
    "duration": "2:17",
    "intro": """<p>Episodes 10-12 kept memory as text. <b>Titans</b> (Google Research, Dec 2024) keeps it in a small
network that is trained while the model runs: every new fact is a training example, and the error of the memory's
guess, the <b>surprise</b>, is what gets written. On a stream of facts as vectors, writing the surprise lets a memory
overwrite changed facts, store more than a window of the same size, and answer about keys it never saw when facts
follow a rule. A deeper memory did not beat a linear one in this simple test.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 10 of this series (retention, adaptation,
transfer); Foundations on gradient descent and matrices. Code: <code>code/x13_a_memory_that_learns_while_it_runs</code>
(Python with PyTorch; about 10 seconds on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Memory as a network trained at test time",
        "segment": (7.7, 44.4),
        "figures": [{"t": 18.2, "caption": "Instead of lines of text, the memory is a small network that keeps "
                                           "training while the model runs."},
                    {"t": 31.9, "caption": "Titans: the memory guesses the value for a key; the error (surprise) drives "
                                           "one gradient step, with momentum and a forget gate."},
                    {"t": 44.2, "caption": "Our test: 400 facts as 64-number key and value vectors, written 3,000 times; "
                                           "halfway, 80 of them change."}],
        "body": [
            """<p>In <b>Titans</b> (Behrouz, Zhong and Mirrokni, Google Research, arXiv 2501.00663, December 2024) the
memory is a network M. Writing a fact (k, v) is a training step: the memory guesses M(k), the loss ‖M(k) − v‖²
measures how surprising the fact is, and one gradient step on that loss stores it. Momentum carries surprise from one
step to the next, and a forget gate (weight decay) makes room.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>Our test strips this to the core: facts are random unit vectors in 64 dimensions, a key that names a
rule and a value that is its content. 400 facts are written 3,000 times in random order; halfway through, 80 of them
get a new value. After every write the memory is asked about a fact seen earlier. Unlike in Titans, the keys and values
are given, not learned projections of the input.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A learning memory stores a fact by taking a gradient step on
how wrong it was about it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is the gradient of ‖M k − v‖² with respect to a matrix M equal to "
                                   "2 (M k − v) kᵀ?",
             "answer": "The loss is a sum over output rows i of (Mᵢ·k − vᵢ)², whose derivative with respect to Mᵢⱼ is "
                       "2 (Mᵢ·k − vᵢ) kⱼ: the outer product of the error and the key.",
             "why": "Chain rule on a squared error of a linear map."},
        ],
    },
    {
        "title": "Adding vs writing the surprise",
        "segment": (44.9, 63.3),
        "figures": [{"t": 63.1, "caption": "Only adding (M += v kᵀ): old facts 43%, changed facts 1%. Writing the "
                                           "surprise (the delta rule): 42% and 30%."}],
        "body": [
            """<p>A <b>Hebbian</b> memory only adds: M += v kᵀ. It recalls 43% of unchanged facts but only 1% of changed
ones, because the old value is never removed: the new one is added on top. The <b>delta rule</b>, M += lr (v − M k) kᵀ,
writes only the difference between the value and the memory's current guess. It is one gradient step on the surprise,
a linear Titans memory without momentum, and it gets 30% of changed facts right.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Writing the error, not the value, lets a memory overwrite what
changed.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If the memory already recalls v exactly for key k, the delta rule changes nothing when "
                                "(k, v) is written again.”",
             "answer": "True.", "why": "The surprise v − M k is zero, so the update is zero. A Hebbian memory would add "
                                      "v kᵀ again.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Capacity: same size, more facts",
        "segment": (63.8, 78.0),
        "figures": [{"t": 77.8, "caption": "With 4,096 numbers: a window holds 32 facts; the linear memory recalls 64 "
                                           "perfectly and 58% at 256 facts (window 12%)."}],
        "body": [
            """<p>Given the same 4,096 numbers, a context window holds 32 key-value pairs and forgets everything older.
The linear memory (a 64 × 64 matrix) recalls 64 facts perfectly and degrades slowly: 58% at 256 facts, against 12% for
the window; at 1,024 facts both are low (15% and 3%). The facts share the weights, so their errors add up as more are
packed in.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>A learned memory compresses: it holds more facts than a window
of the same size, then degrades gracefully.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many key-value pairs of 64 numbers each fit in 32,768 numbers?",
             "answer": "256.", "why": "Each pair is 128 numbers; 32,768 / 128 = 256 (the window 256 of the episode).",
             "key": {"parts": [{"label": None, "value": 256, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Answering what it never saw",
        "segment": (78.5, 96.4),
        "figures": [{"t": 96.2, "caption": "Facts that follow a hidden rule, asked about keys never written: window 8.5%, "
                                           "hebbian 95%, delta 97%, neural 92%."}],
        "body": [
            """<p>When facts follow a hidden rule (here value = normalize(R₂ relu(R₁ key))), a memory that learns a
mapping can answer about keys that were never written: 92-97% for the learned memories after 300 facts, against 8.5%
for a 256-pair window, which can only blend the values of stored keys. On episode 10's benchmark every memory scored
about 6% on transfer; a memory that learns is the first kind that can answer beyond what it stored.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Storing returns what was written; learning can generalize to
what was not.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why can't a context window answer about a key it never stored?",
             "answer": "It can only return (a weighted mix of) the values it holds; with no stored key close to the "
                       "question, the mix is not the right value.",
             "why": "Attention reads stored values; it does not fit a function."},
        ],
    },
    {
        "title": "Depth didn't help here",
        "segment": (96.9, 130.2),
        "figures": [{"t": 115.5, "caption": "The MLP memory ≈ the linear one; neither learned a squared rule (0% on new "
                                            "keys); a window as large as the MLP did best on the stream (56% / 41%)."},
                    {"t": 125.4, "caption": "A learning memory: writes by surprise, overwrites, packs facts, generalizes; "
                                            "its size still limits it."},
                    {"t": 130.0, "caption": "The delta rule in three lines."}],
        "body": [
            """<p>The Titans-style memory (a 2-layer network with momentum, tuned on a different stream) did no better
than the linear one: 40% / 32% on the stream against 42% / 30%. Neither learned a rule with no linear part (value from
the squares of R₁ key: 0% on new keys). And a window as large as the network (256 pairs) did best on the stream, 56% /
41%. In Titans the keys and values are learned projections of the input, inside a large model trained end to end; one
gradient step per fact on fixed random vectors is a much weaker test, so this does not contradict the paper.</p>""",
            "{fig0}",
            """<p>What the toy does show: a memory that learns writes by surprise, can overwrite, packs many facts into
fixed weights and can generalize; its size still limits what it holds.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Test-time learning gives a memory overwrite and
generalization; capacity still comes from size.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The delta rule.",
             "code": """guess = M @ k
surprise = v - guess
M += lr * torch.outer(surprise, k)""",
             "answer": "neural_memory.py runs all five memories; try the Hebbian update M += torch.outer(v, k) on the "
                       "change stream.",
             "why": "Three lines give a memory that can overwrite."},
        ],
    },
]
