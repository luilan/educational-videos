"""Study guide content for The Frontier: Self-Improvement and Memory, episode 6: Repairing a Broken Copy.

Build:  python framework/study_guide.py frontier x06
Every number comes from code/x06_repairing_a_broken_copy (damage_test.py, self_rewrite.py, confirm.py, 2026-11-28)
and the abstract of arXiv 2611.21885.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 6",
    "title": "Repairing a Broken Copy",
    "tagline": "Can a damaged model fix itself, without retraining or the original?",
    "duration": "2:13",
    "intro": """<p>The self-rewriting preprint reports that a badly damaged copy of its 27B model repairs itself. We
broke our small model in one layer, outside what it can edit, and asked four questions. Can the broken copy repair
itself? Can an intact copy repair it? What do random edits do? And what if the damage is milder? The answers show a
simple limit: self-repair needs a working repairer.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4 and 5 of this series (the self-editing
loop, the diagnosis and the probe); How LLMs Work on the MLP and normalization layers. Code:
<code>code/x06_repairing_a_broken_copy</code> (Python with PyTorch and transformers ≥ 5.2; several hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "The claim, and our damage",
        "segment": (7.7, 46.0),
        "figures": [{"t": 25.4, "caption": "arXiv 2611.21885: a damaged copy that “solves almost nothing” repairs itself "
                                           "to over 80% of the original accuracy, on image tasks it never saw."},
                    {"t": 45.8, "caption": "Noise 3× the weights' spread in layer 8's MLP: practice 22.9% → 0%. Switching "
                                           "that MLP off (norm w = −1) brings it back to 16.7%; a new edit, fill, makes "
                                           "that possible."}],
        "body": [
            """<p>The self-rewriting preprint (arXiv 2611.21885, 16 November 2026) reports a second result: a damaged
copy of the model that “solves almost nothing” brings itself back to over 80% of the original accuracy, on image
tasks it never saw, without retraining and without access to the original weights.</p>""",
            "{fig0}",
            """<p>We damaged Qwen3.5-0.8B by adding Gaussian noise, 3 times the weights' spread, to one matrix: layer 8's
MLP output. The copy then solved none of our problems (0% of 48 practice, 200 held-out and 1,000 fresh problems).
The noise is outside the edit language (norm vectors only), so the model cannot just undo it. But there is a way
back: layer 8's post-attention norm feeds that MLP, and setting its vector to w = −1 makes the multiplier 1 + w = 0,
switching the MLP off. That alone brings the practice score back to 16.7% (intact 22.9%). To make this reachable we
added one edit, <b>fill</b>, which sets a whole vector to one value; the prompt says that −1 switches channels off.
The random baseline can use fill too.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Our damage cannot be undone directly, but it can be worked
around: switch the broken part off.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A norm vector entry is w = −1. What does the layer multiply that channel by?",
             "answer": "0.", "why": "1 + w = 0: the channel is switched off.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“Switching the broken MLP off restores the intact model exactly.”",
             "answer": "False.", "why": "Without layer 8's MLP the practice score is 16.7%, not the intact 22.9%: the "
                                        "layer did useful work before it was damaged.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Who can repair it?",
        "segment": (46.5, 89.3),
        "figures": [{"t": 61.7, "caption": "The broken copy cannot write: its diagnosis every round is “I am now ready to "
                                           "start the conversation.”, and 0 of 100 replies are edits."},
                    {"t": 76.6, "caption": "An intact copy as editor: 89 valid edits, a wrong diagnosis, six edits to the "
                                           "broken layer's norm but never switching it off: 0%."},
                    {"t": 89.1, "caption": "Random edits got lucky: round 20 filled layer 8's norm with −1.21, nearly "
                                           "switching the MLP off: 20.4% on fresh problems (intact 34.8%)."}],
        "body": [
            """<p><b>The broken copy repairs itself</b> with episode 5's loop. It could not: the same damage that broke
its arithmetic broke its writing. Its “diagnosis” in every round was “I am now ready to start the conversation.”,
and none of its 100 replies was an edit. Damage the model and you damage the editor.</p>""",
            "{fig0}",
            """<p><b>An intact copy repairs it</b>, reading the broken copy's answers and probe. It wrote 89 valid edits
but diagnosed the wrong problem (“a fundamental misunderstanding of the order of operations”). The probe ranked
layer 8's post-attention norm third; the editor proposed edits to that vector 6 times, but only small scalings and a
fill with +1.1, never −1. Nothing helped: 0%.</p>""",
            "{fig1}",
            """<p><b>Random edits</b> (same edit language, same loop) got lucky in round 20: a fill of layer 8's
post-attention norm with −1.21, multiplier −0.21, nearly switching the MLP off. On 1,000 fresh problems: 20.4%,
against 34.8% for the intact model. Two later random edits raised the practice score to 25% but lowered held-out
from 17% to 16%.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A badly broken model cannot repair itself; here even an
intact copy missed the fix, and chance found it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why could the broken copy not repair itself, even though the fix was one edit?",
             "answer": "The damage broke its ability to write text at all; it could not produce a diagnosis or a valid "
                       "edit, so the loop never had anything to test.",
             "why": "In self-repair the patient is also the doctor."},
            {"kind": "number", "q": "Random edits reached 20.4% and the intact model 34.8%. What fraction of the intact "
                                    "accuracy is that (nearest percent)?",
             "answer": "59%.", "why": "20.4 / 34.8 ≈ 0.59.",
             "key": {"parts": [{"label": None, "value": 59, "tol": 1, "unit": "%"}]}},
        ],
    },
    {
        "title": "A milder break",
        "segment": (89.8, 104.4),
        "figures": [{"t": 104.2, "caption": "Noise 1×: 21.4% on fresh problems; the copy repaired itself in 7 edits, the "
                                            "first on layer 8's norm: 35.2%, back to the intact 34.8%."}],
        "body": [
            """<p>With a third of the noise (1× the spread), the copy still solved 21.4% of the fresh problems and could
still write. It repaired itself in 7 kept edits (81 of its 100 replies were valid). The first kept edit was on the
damaged layer's norm (a fill of layer 8's post-attention vector with about 0). On 1,000 fresh problems it reached
<b>35.2%</b>, the intact model's level (34.8%).</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>When the damage leaves the model able to reason and write,
self-repair with diagnosis, probe and a held-out test works.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The mildly damaged copy ended up more accurate than the intact model on fresh "
                                "problems.”",
             "answer": "True, by a little.", "why": "35.2% against 34.8%, 4 problems in 1,000, which is within noise.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Self-repair needs a working repairer",
        "segment": (104.9, 125.3),
        "figures": [{"t": 117.6, "caption": "A model can repair itself only while the damage leaves the repairer working; "
                                            "in the preprint, only the largest model repaired itself."},
                    {"t": 125.1, "caption": "In code: one line of noise is the damage; the repair is the same diagnose, "
                                            "probe and edit loop."}],
        "body": [
            """<p>Self-repair has a built-in limit: the model that needs fixing is also the one doing the fixing. Our
badly damaged copy lost both abilities at once; a milder break left it able to write and reason, and then it repaired
itself fully. The preprint reports the same limit along another axis, model size: in one model family the smaller
models made no edit or broke themselves, and only the largest improved and repaired itself.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Self-repair works only while the damage spares the
repairer; small or badly damaged models need outside help, and here chance was the only help that worked.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The damage and the repair.",
             "code": """W = model.layers[8].mlp.down_proj.weight
W += 3.0 * W.std() * torch.randn_like(W)        # the damage
for round in range(25):
    diagnose(); probe(); propose_edits(); keep_if_better()   # the repair""",
             "answer": "self_rewrite.py runs the four conditions; confirm.py scores them on 1,000 fresh problems. Try "
                       "noise 2×.",
             "why": "Between 1× and 3× lies the point where the repairer stops working."},
        ],
    },
]
