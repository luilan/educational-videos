"""Study guide content for Interpretability, Hands-On, episode 3: The Logit Lens, Hands-On.

Build:  python framework/study_guide.py interpretability i03
Every number comes from code/i03_logit_lens (lens.py; 2026-12-02).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 3",
    "title": "The Logit Lens, Hands-On",
    "tagline": "When does a real model's answer appear?",
    "duration": "2:08",
    "intro": """<p>The <b>logit lens</b> decodes every layer of a model with its own output layer. On Qwen2.5-0.5B (24
layers) it shows junk in the middle layers and the right capital only at the very end. The <b>tuned lens</b> first
applies one learned linear map per layer; it matches the final distribution far better and finds the answer ranked in
the hundreds already at layer 2. On sums, both lenses see the first digit appear at layer 21, but the tuned lens's
early “knowledge” turns out to be no better than a random digit: lenses need baselines too.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1-2; Deep Dive's episode on the logit lens.
Code: <code>code/i03_logit_lens</code> (Python with PyTorch and transformers; about 50 minutes on a shared CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The logit lens",
        "segment": (7.7, 49.8),
        "figures": [{"t": 35.5, "caption": "The logit lens on “The capital of France is”: the top token every four layers "
                                           "is “ is”, punctuation, junk, underscores; “ Paris” only at the output."},
                    {"t": 49.6, "caption": "Median rank of the right capital (30 prompts): ~50,000th in the middle layers, "
                                           "3,000th at layer 14, 7th at layer 22, 1st only at the output."}],
        "body": [
            """<p>In the adder the answer was readable only after its last layer. Qwen2.5-0.5B has 24. The <b>logit
lens</b> asks when its answer appears: take the residual stream after layer l and apply the model's final norm and
unembedding, as if layer l were the last. On “The capital of France is”, the top token every four layers is “ is”,
then punctuation, junk and underscores, and “ Paris” only at the output.</p>""",
            "{fig0}",
            """<p>Across 30 capitals the median rank of the right answer is around 37,000-77,000 in layers 2-10, about
3,000 at layer 14, 6 (7th place) at layer 22, and first only at the output.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The logit lens decodes every layer as if it already spoke
the output's language.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why might a middle layer decode to junk through the logit lens even if it contains "
                                   "the answer?",
             "answer": "The information may be stored in directions the output layer does not read (a different basis); "
                       "the final layers rotate it into the output's format.",
             "why": "Episode 2: the first digit was 93.5% decodable by a probe but 11% through the output layer."},
        ],
    },
    {
        "title": "The tuned lens",
        "segment": (50.3, 79.0),
        "figures": [{"t": 66.1, "caption": "Mismatch with the final layer (KL): logit lens ~12 nats in the middle layers, "
                                           "tuned lens ~3."},
                    {"t": 78.8, "caption": "Through the tuned lens the right capital ranks in the hundreds from layer 2 and "
                                           "36th by layer 14."}],
        "body": [
            """<p>The <b>tuned lens</b> (Belrose et al., 2023) learns one affine map per layer, starting from the
identity, trained so that decoding (map(h)) matches the final layer's distribution. Trained here on narration paragraphs
from the other series of this repository, it cuts the KL divergence to the final layer from about 12 nats to about 3 in
the middle layers.</p>""",
            "{fig0}",
            """<p>Through the tuned lens the right capital already ranks about 550th at layer 2 and 36th by layer 14:
information about the answer takes shape long before the logit lens can show it (top-1 still only at the output).</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A learned translation per layer reveals information that the
raw output layer cannot read.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A lens ranks the answer with 35 tokens scored above it. In what place is the answer?",
             "answer": "36th (place 36).", "why": "Place = tokens above + 1.",
             "key": {"parts": [{"label": None, "value": 36, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Lenses need baselines",
        "segment": (79.5, 113.1),
        "figures": [{"t": 97.9, "caption": "Sums: the first digit reaches the top at layer 21 (92% of prompts) with either "
                                           "lens; before that the tuned lens ranks the right digit about 6th."},
                    {"t": 112.9, "caption": "The logit lens assumes every layer speaks the output's language; the tuned lens "
                                            "brings its own learned guess; answers appear in the last few layers."}],
        "body": [
            """<p>On 24 sums (“Question: 34 + 36 = ? Answer: ” → first digit “7”), both lenses put the right digit on
top from layer 21 (92% of prompts; 96% from layer 22, as at the output). Before layer 21 the tuned lens ranks the right
digit at a median of 5 tokens below the top (6th place), about where a random digit would sit among the ten digits. The
tuned lens has learned that a digit comes next, not which one: its early “signal” is its own prior.</p>""",
            "{fig0}",
            """<p>So the logit lens assumes every layer speaks the output's language, which early layers do not. The tuned
lens translates, but brings its own learned guess, so it needs a baseline (here: a random digit). In this model the
answers appear in the last few layers.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Compare every lens reading with what the lens would say
without the answer.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Because the tuned lens ranks the right digit 6th at layer 5, the model already knows "
                                "the answer at layer 5.”",
             "answer": "False.", "why": "6th place among digits is what a random digit would get; the lens shows only "
                                        "that a digit is expected.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "In code",
        "segment": (113.6, 120.6),
        "figures": [{"t": 120.4, "caption": "The final norm and output layer applied to any layer; the tuned lens adds one "
                                            "affine map first."}],
        "body": [
            """<p>Both lenses are one line each once the hidden states are available
(<code>output_hidden_states=True</code> in transformers).</p>""",
            "{fig0}",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Two lenses.",
             "code": """h = hidden_states[layer]
logit_lens = model.lm_head(model.model.norm(h))
tuned_lens = model.lm_head(model.model.norm(T[layer](h)))""",
             "answer": "lens.py trains T (one nn.Linear per layer, identity-initialised) and scores both lenses.",
             "why": "Same decoding, different translation."},
        ],
    },
]
