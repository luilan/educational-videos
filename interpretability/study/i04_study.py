"""Study guide content for Interpretability, Hands-On, episode 4: Activation Patching.

Build:  python framework/study_guide.py interpretability i04
Every number comes from code/i04_activation_patching (patching.py; 2026-12-02).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 4",
    "title": "Activation Patching",
    "tagline": "Not where information can be read, but where it is used",
    "duration": "2:03",
    "intro": """<p>Probes and lenses show where information can be read. <b>Activation patching</b> shows where it is
used: run a corrupted prompt, paste in one activation from a clean run, and see whether the clean answer comes back. On
Qwen2.5-0.5B and 23 pairs of “The capital of X is” prompts, the country's position carries the answer through layer 21;
at layer 22 one attention block moves it to the last position. No single later MLP restores more than 30%: the fact
lookup is spread out.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 2-3 (probes, lenses); How LLMs Work on attention
and MLPs. Code: <code>code/i04_activation_patching</code> (Python with PyTorch and transformers; about 50 minutes on a
shared CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Patching",
        "segment": (7.7, 36.1),
        "figures": [{"t": 16.4, "caption": "Probes and lenses ask whether information can be read; patching asks whether it "
                                           "is used, by intervening."},
                    {"t": 35.9, "caption": "Clean “France” vs corrupted “Germany”; paste one activation from the clean run; "
                                           "recovery = (LD patched − LD corrupted) / (LD clean − LD corrupted)."}],
        "body": [
            """<p>Reading is not using: a probe can decode information the model ignores. To show that an activation
matters we must change it and watch the output. <b>Activation patching</b> (causal tracing, Meng et al. 2022) uses two
prompts that differ in one word: clean “The capital of France is” (→ Paris) and corrupted “The capital of Germany is”
(→ Berlin).</p>""",
            "{fig0}",
            """<p>Run the corrupted prompt, but overwrite one activation (one layer, one position) with its value from
the clean run. With LD = logit(Paris) − logit(Berlin), the <b>recovery</b> is (LD<sub>patched</sub> −
LD<sub>corrupted</sub>) / (LD<sub>clean</sub> − LD<sub>corrupted</sub>): 1 means that one activation restores the clean
answer, 0 means it has no effect. Averaged over 23 country pairs whose names are single tokens.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Patching measures causal effect: swap one activation, measure
the change in the output.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "LD clean = 7, LD corrupted = −5, LD after a patch = 4. What is the recovery?",
             "answer": "0.75.", "why": "(4 − (−5)) / (7 − (−5)) = 9 / 12 = 0.75.",
             "key": {"parts": [{"label": None, "value": 0.75, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Where the answer lives, and when it moves",
        "segment": (36.6, 72.2),
        "figures": [{"t": 57.5, "caption": "Recovery when patching the residual stream: the country's position ≈100% up to "
                                           "layer 17, 75% at 21, then 0; the last position 15-30% at layers 18-21, 100% "
                                           "from 22."},
                    {"t": 72.0, "caption": "Patching one attention output at the last position: layer 22 alone restores "
                                           "75%."}],
        "body": [
            """<p>Patching the residual stream at every layer and position gives a map. At the country's position the
clean value restores the answer completely from the embedding up to layer 17 (≥ 94%), 75% at layer 21, then nothing.
At the last position (“ is”) it does almost nothing until layer 18, 15-30% at layers 18-21, and everything from layer
22. Between layers 21 and 22 the answer moves from the country to the last position.</p>""",
            "{fig0}",
            """<p>Which component moves it? Patching only the attention output of one layer at the last position restores
75% for layer 22 and almost nothing for any other layer: one attention block does most of the moving.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A patching map shows where information sits and which component
moves it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does patching the country's position after layer 22 have no effect?",
             "answer": "By then the answer has already been moved to the last position by layer 22's attention; the last "
                       "position no longer reads the country's position, so changing it is too late.",
             "why": "Later layers at the last position decide the output."},
        ],
    },
    {
        "title": "The fact lookup, controls and limits",
        "segment": (72.8, 109.1),
        "figures": [{"t": 86.0, "caption": "Patching one MLP output at the country: layer 1 restores 100% (mostly rewriting "
                                           "the token), later layers at most 30% (layer 5)."},
                    {"t": 99.3, "caption": "Other positions 0% (same words in both prompts); limits: one template, one site "
                                           "at a time, the choice of corrupted prompt."},
                    {"t": 108.9, "caption": "Readable → where it matters: the country's position carries the answer until a "
                                            "late attention layer moves it."}],
        "body": [
            """<p>Patching each layer's MLP output at the country's position: layer 1 restores everything, but that MLP
mostly rewrites the token itself (it acts like an extension of the embedding). After it, no single MLP restores more
than 30% (layer 5; layer 17: 19%). In this model the country-to-capital lookup is spread over several layers.</p>""",
            "{fig0}",
            """<p>The positions “The”, “ capital”, “ of” restore 0%, as they must: their words are identical in both
prompts and nothing before them differs, so their clean and corrupted activations are identical. Patching also has
limits: one
sentence template, one site at a time (the model may compensate elsewhere), and the result depends on which corrupted
prompt defines “nothing”.</p>""",
            "{fig1}",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Interventions establish use; their design (template, corrupted
prompt, site) shapes the answer.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A patching hook.",
             "code": """def overwrite(module, inputs, out):
    out[0][:, pos] = clean_run[layer][pos]
    return out
ld = logits[paris] - logits[berlin]""",
             "answer": "patching.py registers such hooks for the residual stream, attention and MLP outputs.",
             "why": "One hook, one site, one measurement."},
        ],
    },
]
