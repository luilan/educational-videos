"""Study guide content for Train Your Own LLM, episode 4: Training a Tokenizer.

Build:  python framework/study_guide.py train-llm t04
Every number comes from code/t04_tokenizer (tok.json, eval.json, equal_time.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 4",
    "title": "Training a Tokenizer",
    "tagline": "How big should the vocabulary be?",
    "duration": "2:10",
    "intro": """<p>A tokenizer turns text into a sequence of numbered pieces. We trained byte-pair encoding tokenizers
with 1k to 16k pieces on our stories and the same small model on each. Bigger vocabularies give shorter sequences and
a slightly lower loss per character at equal steps, but each step gets slower and the vocabulary table eats
parameters. At equal training time 4,096 pieces wins, so our big model uses it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 3 and the How LLMs Work episode on tokens (the
Deep Dive covers BPE in more detail). Code: <code>code/t04_tokenizer</code> (tokenizers, PyTorch; about 2.5 hours).</div>""",
}

CONCEPTS = [
    {
        "title": "Byte-pair encoding",
        "segment": (7.7, 49.9),
        "figures": [{"t": 17.0, "caption": "Text → pieces → numbers."},
                    {"t": 34.0, "caption": "BPE merges the most common neighbouring pair, again and again."},
                    {"t": 49.5, "caption": "1,024 pieces: 'sunshine' = sun·s·h·ine; 4,096: one piece."}],
        "body": [
            """<p><b>Byte-pair encoding</b> (BPE) starts from the 256 byte values, so any text can be encoded. It then
counts adjacent pairs of pieces in the training text, merges the most frequent pair into a new piece, and repeats until
the vocabulary reaches the chosen size. Frequent words become single pieces; rare words are split into parts.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Trained on our 298,241 cleaned stories: with 1,024 pieces a piece averages 3.2 characters and
"sunshine" is split into sun·s·h·ine; with 4,096 pieces, 4.0 characters and "sunshine" is one piece; 8,192 and 16,384
reach only 4.1. The stories' vocabulary is small (episode 2), so returns diminish fast.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>A larger vocabulary means fewer, longer pieces, with
diminishing returns once common words are covered.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A 1,000-character text averages 4.0 characters per piece. How many pieces?",
             "answer": "250.", "why": "1,000 / 4.",
             "key": {"parts": [{"label": None, "value": 250, "tol": 0.5, "unit": None}]}},
            {"kind": "short", "q": "Why does byte-level BPE start from the 256 bytes?",
             "answer": "So that any text, including unseen words and symbols, can still be encoded.",
             "why": "No unknown-token problem."},
        ],
    },
    {
        "title": "The costs of a big vocabulary",
        "segment": (49.9, 93.2),
        "figures": [{"t": 59.5, "caption": "At width 128 a 16k vocabulary table costs 2.1M parameters, more than the "
                                           "rest of the model (0.79M)."},
                    {"t": 78.5, "caption": "Loss per character after the same 7,000 steps: 1.23, 0.87, 0.78, 0.77, 0.76 "
                                           "bits."},
                    {"t": 92.5, "caption": "Time per step: 92 ms (bytes) to 535 ms (16k)."}],
        "body": [
            """<p>Every piece has a row in the embedding table (tied with the output layer): V × d parameters, 2.1M for
16,384 pieces at width 128, more than the 0.79M of the rest of our small model. And at every position the output layer
scores all V pieces, so a step costs more: 92 ms with bytes, 190 ms with 4k, 535 ms with 16k.</p>""",
            '<div class="figrow">{fig0}{fig2}</div>',
            """<p>Loss per <i>token</i> can't be compared across tokenizers: longer pieces are harder to predict. Loss per
<b>character</b> can: the total loss divided by the number of characters predicted. After the same 7,000 steps it goes
from 1.23 bits per character (bytes) to 0.87 (1k), 0.78 (4k), 0.77 (8k) and 0.76 (16k).</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Compare tokenizers by loss per character, and count both
parameters and time.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many parameters does an 8,192 × 128 vocabulary table have, in millions? (two "
                                    "decimals)",
             "answer": "1.05.", "why": "8,192 × 128 = 1,048,576.",
             "key": {"parts": [{"label": None, "value": 1.05, "tol": 0.005, "unit": None}]}},
            {"kind": "number", "q": "A model's loss is 2.17 nats per token at 4.02 characters per token. What is its "
                                    "loss per character in nats? (three decimals)",
             "answer": "0.540.", "why": "2.17 / 4.02.",
             "key": {"parts": [{"label": None, "value": 0.54, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Equal time, and the decision",
        "segment": (93.2, 130.1),
        "figures": [{"t": 101.0, "caption": "After the same 12.5 minutes: 4k 0.598 loss per character, 16k 0.707."},
                    {"t": 111.5, "caption": "Decision: 4,096 pieces for our big model."},
                    {"t": 121.0, "caption": "Training and using a BPE tokenizer."}],
        "body": [
            """<p>What matters in practice is quality per unit of compute. Comparing the runs after the same 750 seconds
(12.5 minutes): 4,096 pieces reaches 0.598 nats per character, 1,024 0.624, 8,192 0.630, 16,384 0.707 (it has done
only 1,000 steps by then). So we pick 4,096 for our big model. A wider model spends a smaller share of its compute on
the output layer, which is why large models use vocabularies of 50,000 to 250,000 pieces.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>The best vocabulary size depends on the model's size and the
compute budget, not on loss per step alone.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“At equal training time, the 16k vocabulary gave the lowest loss per character.”",
             "answer": "False.", "why": "It came last (0.707); 4k won (0.598).", "key": {"value": False}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Train a byte-level BPE tokenizer.",
             "code": """tok = Tokenizer(models.BPE())
tok.pre_tokenizer = pre_tokenizers.ByteLevel()
tok.decoder = decoders.ByteLevel()
trainer = trainers.BpeTrainer(vocab_size=4096,
    initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
tok.train_from_iterator(stories, trainer=trainer)""",
             "answer": "tok.py: 4.0 characters per piece on our test set.",
             "why": "The initial alphabet guarantees every byte is a piece."},
        ],
    },
]
