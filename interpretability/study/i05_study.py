"""Study guide content for Interpretability, Hands-On, episode 5: Attribution Patching.

Build:  python framework/study_guide.py interpretability i05
Every number comes from code/i05_attribution_patching (attribution.py; 2026-12-02) and episode 4.
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 5",
    "title": "Attribution Patching",
    "tagline": "Every patch at once, from one gradient",
    "duration": "1:45",
    "intro": """<p>Activation patching needs one forward pass per site. <b>Attribution patching</b> estimates every patch
at once from one gradient: the change in the output ≈ (clean activation − corrupted activation) · gradient. On episode
4's 23 country pairs the estimated map matches the real one closely (correlation 0.96; 0.998 for attention outputs) at
a fortieth of the cost, but it underestimates the biggest effects, where a word swap is far from small. Use it to rank,
then confirm with real patches.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (activation patching); Foundations on
derivatives and the chain rule. Code: <code>code/i05_attribution_patching</code> (Python with PyTorch and transformers;
about 20 seconds on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A first-order estimate",
        "segment": (7.7, 35.5),
        "figures": [{"t": 19.7, "caption": "One patching map: 2,921 forward passes for 5 words, 25 layers of residual stream "
                                           "and 23 pairs."},
                    {"t": 35.3, "caption": "ΔLD ≈ (a_clean − a_corrupt) · ∂LD/∂a: one forward and one backward pass estimate "
                                           "every site."}],
        "body": [
            """<p>Episode 4's map of the residual stream took 2,921 forward passes, for a 5-word prompt and a small model.
Real investigations have thousands of components and long prompts. <b>Attribution patching</b> replaces each real
patch with a first-order (Taylor) estimate: the change in the logit difference when activation a is replaced by its
clean value is approximately (a<sub>clean</sub> − a<sub>corrupt</sub>) · ∂LD/∂a.</p>""",
            "{fig0}",
            """<p>The gradient ∂LD/∂a is taken once, on the corrupted run, by one backward pass; it gives the estimate for
every site at the same time. Dividing by LD<sub>clean</sub> − LD<sub>corrupt</sub> turns it into an estimated
recovery, as in episode 4.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A gradient predicts the effect of every small change at once.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A site's activation changes by Δa = (2, −1) between the runs, and the gradient there is "
                                    "(0.5, 1). What is the estimated change in LD?",
             "answer": "0.", "why": "2 × 0.5 + (−1) × 1 = 0.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "How good is it?",
        "segment": (36.0, 72.3),
        "figures": [{"t": 54.0, "caption": "Real patching and the attribution estimate look alike: correlation 0.96 over "
                                           "residual sites, 0.998 for attention outputs; 69 forward passes, 21 seconds."},
                    {"t": 72.1, "caption": "The country's position by layer: real ≈100%, estimate 29-73%; the first MLP: real "
                                           "100%, estimate 36%."}],
        "body": [
            """<p>On the same 23 pairs, the estimated map looks like the real one. The correlation between estimated and
real recovery is 0.96 over all 125 residual-stream sites and 0.998 for the attention outputs at the last position. The
cost: 69 forward passes and 23 backward passes (21 seconds), against 2,921 forward passes.</p>""",
            "{fig0}",
            """<p>But the largest effects are underestimated. At the country's position the real recovery is about
100% through the early layers; the estimate is 29% at the embedding, 52% at layer 5 and 64-73% later. For the first
MLP: real 100%, estimate 36%. The gradient is a local slope taken at the corrupted activation; swapping a whole word
moves the activation far from there, where the model is no longer linear.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Linear estimates are good for small changes and unreliable
for large ones.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If attribution patching estimates 36% for a site, a real patch there will restore about "
                                "36%.”",
             "answer": "False.", "why": "The first MLP at the country was estimated at 36% and really restored 100%.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Rank, then confirm",
        "segment": (72.8, 98.7),
        "figures": [{"t": 85.1, "caption": "Attention output at the last position: layer 22 stands out in both, estimate 63%, "
                                           "real 75%. Estimate everything, then patch the top few for real."},
                    {"t": 93.0, "caption": "Attribution patching trades accuracy for speed: it finds where to look; real "
                                           "interventions decide."},
                    {"t": 98.5, "caption": "The activation difference times its gradient, summed over the hidden dimension."}],
        "body": [
            """<p>The ranking survives even where the size does not: layer 22's attention output at the last position
stands out in both (estimate 63%, real 75%), and the last position after layer 22 is estimated at 90-94% (real 100%).
The practical recipe: estimate every site cheaply, then patch the top few for real.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Use cheap estimates to choose where to intervene, and real
interventions to measure.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The estimate.",
             "code": """est = ((a_clean - a_corrupt) * a_corrupt.grad).sum(-1)
recovery = est / (ld_clean - ld_corrupt)""",
             "answer": "attribution.py computes it for the residual stream, attention and MLP outputs and compares with "
                       "real_patching.json.",
             "why": "One multiplication per site."},
        ],
    },
]
