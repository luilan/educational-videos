"""Study guide content for Train Your Own LLM, episode 14: Shipping It.

Build:  python framework/study_guide.py train-llm t14
Every number comes from code/t14_shipping (ship.json, check_cache.txt, chat_samples.txt) and
code/t13_preference_tuning/eval_dpo.json.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 14",
    "title": "Shipping It",
    "tagline": "Smaller, faster, and in your hands",
    "duration": "2:10",
    "intro": """<p>The series finale. Storing the linear layers' weights as 8-bit integers shrinks the model file from 90
MB to 34 MB, at a small cost: loss per character +2.7%, requested words 42% → 38%. A KV cache plus int8 makes generation
13.5 times faster on four threads, with exactly the same tokens as before from the cache. A short script turns three
words into a story. Then a look back over the whole recipe.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 10 and 13. Code: <code>code/t14_shipping</code>
(about 30 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Quantisation: smaller, almost as good",
        "segment": (7.7, 42.6),
        "figures": [{"t": 32.0, "caption": "90 MB in float32; 34 MB with int8 linear layers (embeddings stay "
                                           "float32)."},
                    {"t": 42.0, "caption": "int8 costs +2.7% loss per character and 42% → 38% of requested words."}],
        "body": [
            """<p>22.5 million parameters at 4 bytes is 90 MB. Dynamic quantisation stores the weights of every linear
layer as 8-bit integers with a scale factor and converts activations on the fly; the embedding tables (4,096 × 640 plus
256 positions, about 11 MB) stay in float32. The file shrinks to 34 MB.</p>""",
            '{fig0}',
            """<p>Rounding weights to 256 levels changes the model a little: loss per character on 200 test stories goes
from 0.359 to 0.369 (+2.7%), and on the 300 test requests the share of requested words drops from 41.6% to 38.4% (all
three: 25 → 17 of 300). Always measure the task you care about after quantising, not only the loss.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Quantisation trades a little quality for a lot of size and
speed; measure both sides.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many MB do 19.7 million linear-layer weights take in int8, ignoring scales?",
             "answer": "19.7 MB.", "why": "One byte per weight.",
             "key": {"parts": [{"label": None, "value": 19.7, "tol": 0.05, "unit": "MB"}]}},
            {"kind": "number", "q": "By what percentage does loss per character rise from 0.359 to 0.369? (one "
                                    "decimal)",
             "answer": "2.8%.", "why": "0.369 / 0.359 = 1.0279 (from the unrounded values: 2.7%).",
             "key": {"parts": [{"label": None, "value": 2.8, "tol": 0.15, "unit": "%"}]}},
        ],
    },
    {
        "title": "The KV cache: faster, identical",
        "segment": (42.6, 75.2),
        "figures": [{"t": 56.0, "caption": "Without a cache every step recomputes the whole prefix; with one, each "
                                           "step adds one position."},
                    {"t": 68.0, "caption": "4 threads: 41 tokens/s plain, 162 with the cache, 554 with cache + int8."},
                    {"t": 74.5, "caption": "Greedy decoding with and without the cache: identical tokens."}],
        "body": [
            """<p>Plain generation runs the whole sequence through the model for every new token, so generating n tokens
costs about n²/2 positions of work. A KV cache keeps, in every attention layer, the keys and values of the positions
already processed; each new token then computes only its own query, key and value and attends to the cached ones.</p>""",
            '{fig0}',
            """<p>On four threads (a laptop-like setting), 200 tokens: 41 tokens per second without the cache, 162 with
it, 554 with the cache and int8 weights: 13.5 times the plain speed. The cache is exact: greedy decoding gives the same
200 tokens with and without it.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>The KV cache is a pure speed-up: the same computation,
without repeating work.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Without a cache, generating 200 tokens after a 5-token prompt runs sequences of "
                                    "length 5, 6, …, 204 through the model. How many positions is that in total?",
             "answer": "20,900.", "why": "(5 + 204) × 200 / 2 = 20,900; with a cache it is 5 + 199 = 204.",
             "key": {"parts": [{"label": None, "value": 20900, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“A KV cache makes generation faster but slightly changes the output.”",
             "answer": "False.", "why": "It computes exactly the same thing; check_cache.py shows identical tokens.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The whole recipe",
        "segment": (75.2, 118.5),
        "figures": [{"t": 88.0, "caption": "chat.py: three words in, a story out."},
                    {"t": 102.0, "caption": "Fourteen episodes, from a budget to a shipped model."},
                    {"t": 112.0, "caption": "Tiny next to real chatbots, but the same recipe."},
                    {"t": 118.0, "caption": "Quantisation and the cache in code."}],
        "body": [
            """<p><code>chat.py</code> loads the model and the tokenizer, formats the request exactly as in training and
generates with the cache. With everyday words (dragon, cookie, brave) it writes a coherent story that uses all three;
with the rarer words of the test set it often misses some.</p>""",
            '{fig0}',
            """<p>The series built every stage of a modern language model on one CPU server: a compute budget, data and
cleaning, a tokenizer, sizing, a first run and its failure modes, a scaling law (too optimistic when extrapolated), a
25-hour pretraining run, honest evaluation, memorisation checks, instruction tuning (two attempts), preference tuning
and shipping. Real chatbots have thousands of times more parameters and far broader data, but the stages are the
same.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            '{fig3}',
            """<div class="box key"><b class="t">Key idea</b>A chatbot is a pretrained model plus instruction tuning,
preference tuning and engineering for size and speed; every stage can be built and measured at small scale.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Preference tuning in episode 13 gave a bigger gain in requested words than "
                                "instruction tuning did in episode 12.”",
             "answer": "False.", "why": "Instruction tuning: 14% → 31% (+17 points over two attempts); DPO: 31% → 42% "
                                       "(+11), but in 5 minutes instead of hours.",
             "key": {"value": False}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Quantise the model and generate with a cache.",
             "code": """q = torch.ao.quantization.quantize_dynamic(
        model, {torch.nn.Linear}, dtype=torch.qint8)
ids = generate_cached(q, prompt, 200, temperature=0.8, eot=eot)
print(tk.decode(ids))""",
             "answer": "ship.py: 33.6 MB, 554 tokens/s on 4 threads.",
             "why": "Dynamic quantisation needs no calibration data; the activations are quantised on the fly."},
        ],
    },
]
