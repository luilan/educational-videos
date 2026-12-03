"""Study guide content for Interpretability, Hands-On, episode 12: Editing a Fact.

Build:  python framework/study_guide.py interpretability i12
Every number comes from code/i12_editing_a_fact (rome.py, analysis.py; 2026-12-03).
"""

LESSON = {
    "series": "Interpretability, Hands-On",
    "label": "Episode 12",
    "title": "Editing a Fact",
    "tagline": "Change one thing a model knows, and check what else moved",
    "duration": "1:57",
    "intro": """<p>ROME edits one fact by adding a rank-one matrix to one MLP layer. On Qwen2.5-0.5B we move ten
landmarks to new cities, the Eiffel Tower to Rome among them. At layer 2 every edit works, every paraphrase follows,
and 17 of 18 nearby landmarks keep their city; a random change of the same size does nothing. At later layers the
edits still pass the prompt, paraphrase and perplexity tests, yet they move other landmarks too: after the Eiffel Tower
edit at layer 16, “The Louvre is located in Rome, Italy”. The reason is measurable: later, the keys of different
landmarks look alike, so the edit fires on all of them.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (patching: where facts live) and How LLMs Work on
MLP layers. Code: <code>code/i12_editing_a_fact</code> (Python with PyTorch and transformers; about 1.5 hours on a CPU
for everything).</div>""",
}

CONCEPTS = [
    {
        "title": "A fact as a key and a value",
        "segment": (7.7, 39.7),
        "figures": [{"t": 21.6, "caption": "Qwen2.5-0.5B: “The Eiffel Tower is located in the city of” → Paris (54%). ROME, "
                                           "Meng et al., 2022."},
                    {"t": 39.5, "caption": "The MLP's down-projection W maps a key (the activation at “Tower”) to a value; "
                                           "a rank-one update rewires that one key."}],
        "body": [
            """<p>Episode 4 found facts being looked up at the subject's position. <b>ROME</b> (Rank-One Model Editing,
Meng, Bau, Andonian and Belinkov, 2022) turns that into an edit. It reads the second matrix of an MLP layer, the
down-projection W, as a memory: the <b>key</b> k is the MLP's hidden activation at the subject's last token
(“Tower”), and the <b>value</b> W k is what the layer writes into the residual stream.</p>""",
            "{fig0}",
            """<p>To make the model say Rome, ROME first finds a value v_new that does it: a vector δ, added to the layer's
output at “Tower”, is optimised until the model answers Rome (with a penalty that keeps “The Eiffel Tower is a …”
unchanged). Then it changes W so that W' k = v_new, with the smallest possible effect on other keys:</p>
<p style="text-align:center"><code>W' = W + (v_new − W k) uᵀ / (uᵀ k),  u = C⁻¹ k</code></p>
<p>C is the matrix of average products of keys over ordinary text (here 60,028 tokens of our own episode texts).
Dividing by C makes u point where typical keys are rare, so typical keys are barely affected. The change is a single
outer product: rank one.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A rank-one update can change what one key maps to: the output
for any key x changes by (v_new − W k) · (uᵀx / uᵀk).</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "From the formula, how much of the edit is applied to another key x?",
             "answer": "The fraction uᵀx / uᵀk of the full change v_new − W k.",
             "why": "W'x − Wx = (v_new − W k)(uᵀx)/(uᵀk); for x = k the fraction is 1."},
        ],
    },
    {
        "title": "Testing the edit",
        "segment": (40.2, 60.5),
        "figures": [{"t": 50.4, "caption": "Ten edits at layer 2: 10 of 10 work, 30 of 30 paraphrases follow. “To see the "
                                           "Eiffel Tower, I booked a flight to Rome.”"},
                    {"t": 60.3, "caption": "Specificity: 17 of 18 nearby landmarks keep their city. A random rank-one change "
                                           "of the same size: 0 of 10 edits."}],
        "body": [
            """<p>An edit should pass three kinds of test. <b>Efficacy</b>: the edited prompt now prefers the new city.
<b>Generalisation</b>: other phrasings (“Tourists who want to see the Eiffel Tower travel to the city of”) follow.
<b>Specificity</b>: things that should not change don't, such as other landmarks in the same city. We made ten edits
(Colosseum → London, Big Ben → Berlin, …), each alone on the unedited model.</p>""",
            "{fig0}",
            """<p>At layer 2, all ten edits work and all 30 paraphrases follow. Of the 18 neighbouring landmarks the model
knew (the Louvre, the Arc de Triomphe, …), 17 keep their city. Perplexity on held-out text moves from 51.18 to 51.19.
The control, a random rank-one change of the same size, makes none of the ten edits.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Test an edit three ways: does it work, does it generalise,
and does everything else stay the same?</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of the neighbours kept their city at layer 2 (17 of 18; percent, 0 decimals)?",
             "answer": "94%.", "why": "17 / 18 = 0.944.",
             "key": {"parts": [{"label": None, "value": 94, "tol": 0.6, "unit": "%"}]}},
        ],
    },
    {
        "title": "Where you edit matters",
        "segment": (61.0, 109.4),
        "figures": [{"t": 76.5, "caption": "Later layers: edits and paraphrases still 100%, perplexity unchanged, but neighbours "
                                           "kept fall from 17 to 2 of 18; at layer 16 the Louvre is “in Rome, Italy”."},
                    {"t": 92.2, "caption": "The edit fires on other landmarks' keys: 4% at layer 2, 54% at layer 16. "
                                           "Fine-tuning shows the same trend."},
                    {"t": 102.8, "caption": "An edit can pass every test it was built for and still change other facts."},
                    {"t": 109.2, "caption": "The rank-one update in code."}],
        "body": [
            """<p>The same ten edits at layers 5, 8, 12 and 16 still pass the prompt and paraphrase tests every time, and
perplexity stays between 51.18 and 51.31. But neighbours kept fall to 8, 4, 0 and 2 of 18. After the Eiffel Tower edit
at layer 16, the model writes “The Louvre is located in Rome, Italy”, and 6 of 8 landmarks in other cities (Big Ben,
the Forbidden City, …) also move to Rome.</p>""",
            "{fig0}",
            """<p>The formula says why. An edit applies the fraction uᵀx / uᵀk to another key x. For neighbouring landmarks
that fraction is 3.6% at layer 2 and 53.5% at layer 16, because later in the model the keys of different landmarks are
more alike (cosine 0.07 against 0.66): the key at “Tower” encodes less “Eiffel” and more “a famous landmark”. Plain
fine-tuning of the same matrix follows the same trend (90% of neighbours kept at layer 2, 15% at layer 16), so in our
runs the layer matters more than the method.</p>""",
            "{fig1}",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>The tests an edit was designed for can all pass while it breaks
facts nobody checked. Always test what should stay the same.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The rank-one update.",
             "code": """k = keys_at_subject(prompts).mean(0)            # the key: MLP input at "Tower"
u = torch.linalg.solve(C, k)                     # its direction under the covariance
W += torch.outer(v_new - W @ k, u) / (u @ k)     # rank-one: W k = v_new""",
             "answer": "rome.py implements this (Editor.rome); analysis.py measures uᵀx / uᵀk for other subjects.",
             "why": "Try a layer between 2 and 5, or apply all ten edits at once and measure the neighbours."},
        ],
    },
]
