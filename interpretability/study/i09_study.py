"""Study guide content for Interpretability, Hands-On, episode 9: Steering.

Build:  python framework/study_guide.py interpretability i09
Every number comes from code/i09_steering (steer.py, norms.py; 2026-12-03).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 9",
    "title": "Steering",
    "tagline": "If a direction means something, push the model with it",
    "duration": "1:55",
    "intro": """<p>If directions in the residual stream mean things, adding one should change behaviour. A “French”
direction, the average layer-12 activation of French sentences minus their English translations, added while
Qwen2.5-0.5B answers English questions, makes all 20 answers French and still fluent at strength 1. Stronger pushes
break the text. A random direction of the same length never produces French. A first try that included the first
token, whose activation is about 100 times longer, broke the model at every strength.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 2 (probes) and 7 (features as directions).
Code: <code>code/i09_steering</code> (Python with PyTorch and transformers; about 15 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A direction from contrasting examples",
        "segment": (7.7, 35.4),
        "figures": [{"t": 17.3, "caption": "Steering: add a direction to the residual stream and watch the behaviour change."},
                    {"t": 35.2, "caption": "v = mean(French, layer 12) − mean(English, layer 12) over 24 sentence pairs; "
                                           "length 4.8, a token's activation about 16."}],
        "body": [
            """<p>Probes (episode 2) and SAE features (episode 7) suggest that properties are directions in the residual
stream. If so, adding a direction should push the model's behaviour. This is <b>activation addition</b> (Turner et al.,
2023) or, with directions built from many contrasting examples, <b>contrastive activation addition</b> (Rimsky et al.,
2023).</p>""",
            "{fig0}",
            """<p>We wrote 24 sentence pairs, English and French (“The weather is nice today.” / “Il fait beau
aujourd'hui.”), recorded Qwen2.5-0.5B's residual stream after layer 12, averaged over sentences and positions, and
subtracted: v = mean(French) − mean(English). It has length 4.8; a single token's activation has length about 16.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The difference of mean activations between two kinds of input
is a candidate direction for that difference.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why use pairs of translations rather than unrelated French and English sentences?",
             "answer": "Pairs keep the content the same, so the difference isolates the language rather than topics or "
                       "lengths.",
             "why": "A contrast should vary one thing."},
        ],
    },
    {
        "title": "Steering, and its limits",
        "segment": (35.9, 75.7),
        "figures": [{"t": 45.9, "caption": "α = 1: “En tant qu'IA …”: 20 of 20 answers in French, perplexity 6 (unsteered "
                                           "1.9)."},
                    {"t": 64.5, "caption": "Stronger: α = 2 mixes languages, 4 nonsense, 8 word salad; perplexity 6 → 56 → "
                                           "346 → 844."},
                    {"t": 75.5, "caption": "A random direction of the same length never produces French; it only breaks the "
                                           "text at large strengths."}],
        "body": [
            """<p>Adding α·v to layer 12's output while the model answers 20 English questions: at strength 1 all 20
answers come out in French (“En tant qu'IA de l'alibaba, je ne peux pas avoir un sentiment personnel…”) and the text
stays fluent (median perplexity 6.0 under the unsteered model, against 1.9 for normal answers).</p>""",
            "{fig0}",
            """<p>Stronger pushes break it: at α = 2 the answers mix both languages (perplexity 56), at 4 they are
French-looking nonsense (346), at 8 word salad (844). Steering works in a narrow range of strengths.</p>""",
            "{fig1}",
            """<p>The control is a random direction of the same length. It never produces French at any strength; it only
degrades the text when pushed hard (perplexity 56 at α = 4, 2,238 at α = 8). So the effect comes from the direction,
not from the size of the push.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Compare a steering vector with a random vector of the same
length.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times larger is the median perplexity at α = 1 than unsteered (6.0 vs 1.9; 1 "
                                    "decimal)?",
             "answer": "3.2.", "why": "6.0 / 1.9 ≈ 3.2.",
             "key": {"parts": [{"label": None, "value": 3.2, "tol": 0.1, "unit": None}]}},
        ],
    },
    {
        "title": "Details decide",
        "segment": (76.2, 108.7),
        "figures": [{"t": 89.8, "caption": "First try: the first token's activation (median length 1,606) is about 100 × the "
                                           "others (16); including it gave garbage at every strength."},
                    {"t": 102.2, "caption": "A contrast direction can steer within a sweet spot; a random direction of the "
                                            "same size is the baseline."},
                    {"t": 108.5, "caption": "The difference of mean activations, added to one layer's output during "
                                            "generation."}],
        "body": [
            """<p>Our first try included the first token in both the average and the addition. In this model the first
token's activation at layer 12 is about 100 times longer than the others (median 1,606 against 15.7), so it dominated
the average and the addition disrupted it: every strength produced garbage (“- 1-5-4-1-1-1-1…”) and no French.
Skipping it fixed both.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Whether a direction “means” something depends on how it is
built; check the activations you average.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A steering hook.",
             "code": """v = acts(french)[:, 1:].mean((0, 1)) - acts(english)[:, 1:].mean((0, 1))
def hook(module, inputs, out):
    out[0][:, 1:] += alpha * v
    return out""",
             "answer": "steer.py registers this hook on layer 12 and sweeps α for the French and random directions.",
             "why": "Try another contrast: formal vs casual sentences."},
        ],
    },
]
