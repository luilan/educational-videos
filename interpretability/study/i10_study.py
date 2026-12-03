"""Study guide content for Interpretability, Hands-On, episode 10: Induction Heads, Hands-On.

Build:  python framework/study_guide.py interpretability i10
Every number comes from code/i10_induction_heads (induction.py, log_fixed_offset.txt; 2026-12-03).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 10",
    "title": "Induction Heads, Hands-On",
    "tagline": "Watch a copying circuit appear during training",
    "duration": "2:02",
    "intro": """<p>An induction head completes patterns: if A was followed by B earlier and A appears again, predict B.
We train a tiny two-layer, attention-only model on random tokens with a repeated segment and watch the mechanism
appear. For 600 steps the loss on the predictable tokens sits at chance; between steps 700 and 800 it collapses, in the
same window in which previous-token heads (layer 1) and induction heads (layer 2) appear. Removing either kind of head
brings the loss back up, and a one-layer model, which cannot build the circuit, never gets below 2.59.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> Deep Dive's induction-heads episode explains the circuit;
this one builds it. Code: <code>code/i10_induction_heads</code> (Python with PyTorch; about 3 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A task that needs an induction head",
        "segment": (7.7, 50.4),
        "figures": [{"t": 21.9, "caption": "[A][B] … [A] → [B]: the pattern an induction head completes (Olsson et al., "
                                           "Anthropic, 2022)."},
                    {"t": 37.7, "caption": "Random tokens with a 16-token segment repeated 17–25 positions later; only "
                                           "the second copy is predictable."},
                    {"t": 50.2, "caption": "First try: the copy always at position 20. A 1-layer model solved it by "
                                           "position alone."}],
        "body": [
            """<p>An <b>induction head</b> is an attention head that looks back for the previous occurrence of the current
token and copies the token that came after it: [A][B] … [A] → [B]. Olsson et al. (Anthropic, 2022) found such heads in
models of every size, and found that they form suddenly during training, at the same moment the model gets much better
at using its context.</p>""",
            "{fig0}",
            """<p>To watch one form, we train a tiny transformer from scratch: two layers of four attention heads each, no
MLPs. Each training sequence has 48 random tokens from a vocabulary of 64, with one segment of 16 tokens appearing
twice. Inside the second copy the next token is predictable by copying; everywhere else it is random, and the best
possible loss is chance, ln 64 = 4.16.</p>""",
            "{fig1}",
            """<p>Our first version always started the copy at position 20. A one-layer model solved it perfectly (loss 0.00
on the copy) by attending to a fixed offset; no induction head was needed. When the copy moves from sequence to
sequence (17 to 25 positions later), the model must find the earlier copy by its content, and that is what an
induction head does.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A model learns the cheapest mechanism the data allows. To study
a mechanism, design data that forces it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why can a fixed distance between the copies be solved without an induction head?",
             "answer": "The token to copy is always at the same relative position, so one head can attend there by "
                       "position alone.",
             "why": "Induction is needed only when the earlier copy must be found by its content."},
        ],
    },
    {
        "title": "A sudden phase change",
        "segment": (50.9, 82.6),
        "figures": [{"t": 67.7, "caption": "Loss on predictable tokens: at chance (4.16) until step 600, 3.7 at 700, 1.35 "
                                           "at 800, 0.17 at the end. Unpredictable tokens stay near chance."},
                    {"t": 82.4, "caption": "In the same window: previous-token heads in layer 1 (0.48, 0.46) and "
                                           "induction heads in layer 2 (0.95, 0.94)."}],
        "body": [
            """<p>With random distances, for 600 steps the loss on the predictable tokens stays near chance (4.15 at step
500, 4.06 at 600). Then, between steps 700 and 800, it drops from 3.69 to 1.35, and it ends at 0.17 after 4,000
steps. The loss on the unpredictable tokens stays at or slightly above chance (4.16 to 4.30), as it should: nothing there can be predicted.</p>""",
            "{fig0}",
            """<p>We measured two attention scores every 100 steps. The <b>previous-token score</b> of a layer-1 head is its
average attention from each position to the one just before; heads 3 and 4 end at 0.48 and 0.46. The <b>induction
score</b> of a layer-2 head is its attention from a position in the second copy to the token right after the earlier
copy of the current token; heads 2 and 3 end at 0.95 and 0.94. Both scores rise in the same window as the loss drops:
at step 700 all induction scores are below 0.2, at step 800 they are 0.23–0.82.</p>""",
            "{fig1}",
            """<p>The two heads work together. The previous-token head writes into each position which token came before it.
The induction head then matches the current token against that information: the position after the earlier copy of A
says "the token before me was A", so the induction head attends there and copies B.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A circuit can appear all at once: the loss curve and the
attention scores move together.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "By how much did the loss on predictable tokens fall between steps 700 and 800 (3.69 "
                                    "→ 1.35; 2 decimals)?",
             "answer": "2.34.", "why": "3.69 − 1.35 = 2.34, more than half of the drop from chance happens in 100 steps.",
             "key": {"parts": [{"label": None, "value": 2.34, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Proving the heads matter",
        "segment": (83.1, 116.1),
        "figures": [{"t": 98.6, "caption": "Loss on predictable tokens with one head removed: previous-token head 2.17, "
                                           "induction heads 1.98 and 1.90 (intact 0.17); a 1-layer model 2.59."},
                    {"t": 107.8, "caption": "Four kinds of evidence: attention patterns, timing, ablation, and a model "
                                            "that can't build the circuit."},
                    {"t": 115.9, "caption": "The induction score in code."}],
        "body": [
            """<p>Attention patterns are correlations. To test cause, we removed (zeroed) one head at a time. Removing the
main previous-token head (layer 1, head 3) raises the loss on predictable tokens from 0.17 to 2.17; removing either main
induction head raises it to about 2 (1.98 and 1.90). Removing a head that scored low barely matters (0.20 to 0.28).</p>""",
            "{fig0}",
            """<p>The control is architectural: a one-layer model has no second layer for the induction head to read the
previous-token head's output. Trained the same way, it ends at 2.59 on the predictable tokens. The trick needs two heads
in two layers.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Trust a mechanism when several independent tests agree: what
the heads attend to, when they form, what breaks without them, and what fails without the architecture to build them.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The induction score of one head.",
             "code": """q = torch.arange(s2 + 1, s2 + 15)        # positions inside the second copy
k = q - (s2 - s1) + 1                     # the token after the earlier copy
induction_score = attn[1][:, head, q, k].mean()""",
             "answer": "induction.py computes it for every layer-2 head every 100 steps.",
             "why": "Try a vocabulary of 16: repeats inside the random part make copying ambiguous."},
        ],
    },
]
