"""Study guide content for Train Your Own LLM, episode 1: The Plan and the Budget.

Build:  python framework/study_guide.py train-llm t01
Every number comes from code/t01_the_plan_and_the_budget/budget.py (results.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 1",
    "title": "The Plan and the Budget",
    "tagline": "What can one CPU server train?",
    "duration": "2:02",
    "intro": """<p>This series trains one small language model from scratch, on one CPU server without a GPU: data,
tokenizer, model, training, evaluation, then a chatbot. Before anything else we need a budget. Training costs about
6 × parameters × tokens operations; we measured how fast our server trains four model sizes and found that a model of
about 16 million parameters can read about 350 million tokens in a day, which is close to the compute-optimal 20 tokens
per parameter.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How LLMs Work (what a transformer is and how it is
trained). Code: <code>code/t01_the_plan_and_the_budget</code> and the shared model in <code>code/tinyllm</code>
(PyTorch; about 5 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Compute = 6 × parameters × tokens",
        "segment": (7.7, 34.4),
        "figures": [{"t": 17.5, "caption": "The pipeline we will build, on one server with no GPU."},
                    {"t": 33.5, "caption": "compute ≈ 6 × parameters × tokens; GPT-3 ≈ 3 × 10²³ operations."}],
        "body": [
            """<p>Each token a model trains on costs about 2 multiply-adds per parameter in the forward pass and about 4
in the backward pass, so training costs roughly <b>C ≈ 6 N D</b> operations for N parameters and D tokens (attention
adds a bit more for long contexts). GPT-3, with N = 175 billion and D = 300 billion, needed about 3 × 10²³.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Training cost grows with parameters times tokens: double
either, double the cost.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "About how many operations does it take to train a 10-million-parameter model on "
                                    "100 million tokens? (in units of 10¹⁵)",
             "answer": "6.", "why": "6 × 10⁷ × 10⁸ = 6 × 10¹⁵.",
             "key": {"parts": [{"label": None, "value": 6, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“Doubling the number of training tokens roughly doubles the training compute.”",
             "answer": "True.", "why": "C ≈ 6ND is linear in D.", "key": {"value": True}},
        ],
    },
    {
        "title": "Measuring our server",
        "segment": (34.4, 71.7),
        "figures": [{"t": 51.0, "caption": "Training speed on 8 threads: 21,162 / 8,031 / 4,027 / 1,964 tokens per "
                                           "second for 1.4M / 5.9M / 15.9M / 33.8M parameters."},
                    {"t": 60.5, "caption": "Bigger models keep the processor busier: 172 to 398 billion operations per "
                                           "second."},
                    {"t": 71.0, "caption": "Tokens read in one day: 1,828, 694, 348 and 170 million."}],
        "body": [
            """<p>We timed a minute of real training steps (AdamW, batches of 16 sequences of 256 tokens) for four sizes
of our model, on 8 of the server's 16 threads because the machine is shared. Smaller models are faster per token but
use the processor less efficiently: 172 billion operations per second for the 1.4M model, 398 billion for the 33.8M one
(computed as 6N × tokens/s).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>One day is 86,400 seconds, so tokens per day = tokens per second × 86,400: 1.8 billion for the smallest
model, 348 million for the 15.9M model, 170 million for the largest.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Measure throughput first; it turns "how big a model?" into
arithmetic.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model trains at 4,027 tokens per second. How many million tokens is that in a day? "
                                    "(nearest million)",
             "answer": "348.", "why": "4,027 × 86,400 = 347.9 million.",
             "key": {"parts": [{"label": None, "value": 348, "tol": 1, "unit": None}]}},
            {"kind": "number", "q": "The 15.9M model reads 4,027 tokens/s. With C ≈ 6N per token, how many billion "
                                    "operations per second is that? (nearest whole number)",
             "answer": "About 384.", "why": "6 × 15.9 × 10⁶ × 4,027 = 3.84 × 10¹¹ (budget.py: 383 with unrounded N).",
             "key": {"parts": [{"label": None, "value": 384, "tol": 2, "unit": None}]}},
        ],
    },
    {
        "title": "The compute-optimal size",
        "segment": (71.7, 122.3),
        "figures": [{"t": 85.5, "caption": "Tokens per parameter after one day; the Chinchilla optimum is about 20. The "
                                           "15.9M model gets 22."},
                    {"t": 102.5, "caption": "The plan: ~16M parameters, about one day, TinyStories."},
                    {"t": 114.0, "caption": "Measuring throughput in code."}],
        "body": [
            """<p>For a fixed compute budget, should we train a bigger model on fewer tokens or a smaller one on more?
DeepMind's Chinchilla study (Hoffmann et al., 2022) found that loss is lowest at about <b>20 tokens per parameter</b>.
In one day our 15.9M model reaches 22 tokens per parameter, right on target; the 1.4M model would see 1,354 (it is too
small to use that much data well) and the 33.8M model only 5 (it would need about four days).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>So the plan for the series: a model of about 16 million parameters, trained for about a day, about
3.3 × 10¹⁶ operations, roughly ten million times less than GPT-3. To make that enough for fluent text we train on
TinyStories, short stories in simple English written for exactly this purpose (episode 2). Episode 8 will check the
20-tokens-per-parameter rule on our own models.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Pick the model size so that the tokens you can afford are
about 20 per parameter.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A budget allows 400 million training tokens. At 20 tokens per parameter, about how "
                                    "many million parameters should the model have?",
             "answer": "20.", "why": "400M / 20.",
             "key": {"parts": [{"label": None, "value": 20, "tol": 0.01, "unit": None}]}},
            {"kind": "number", "q": "The 33.8M model needs 20 × 33.8M tokens at 1,964 tokens/s. How many hours? (one "
                                    "decimal)",
             "answer": "About 95.6.", "why": "676M / 1,964 / 3,600 = 95.6 h (budget.py: 95.5 with unrounded N), about "
                                            "four days.",
             "key": {"parts": [{"label": None, "value": 95.6, "tol": 0.3, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Measure your own machine's training speed.",
             "code": """t0 = time.perf_counter()
_, loss = model(x, y); loss.backward(); opt.step()
step = time.perf_counter() - t0
tokens_per_s = batch * context / step""",
             "answer": "budget.py averages a minute of steps after two warm-up steps.",
             "why": "The first steps are slower (memory allocation), so skip them."},
        ],
    },
]
