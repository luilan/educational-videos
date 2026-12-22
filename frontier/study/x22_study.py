"""Study guide content for The Frontier, episode 22: The Wrong Notebook.

Build:  python framework/study_guide.py frontier x22
Paper numbers: arXiv 2612.23467 (14 Dec 2026), Table 3, Figure 5, section 2 and the worked example. Our numbers: code/x22_wrong_notebook.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 22",
    "title": "The Wrong Notebook",
    "tagline": "Can an AI find its own false leads?",
    "duration": "2:12",
    "intro": """<p>An AI that improves itself builds on its own notes. If a note is wrong, the next experiments follow a false lead. A paper
from December 2026 tested whether AI systems can find such mistakes in a real lab notebook: the best of six found 39% in one run. In our small
test, a second model trusted what the auditor had missed: it built in 36 of 42 undetected false leads.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 12 (managed notes) and 21 (learn or forget) help, but aren't needed.
Code and all answers: <code>code/x22_wrong_notebook</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Mistakes in a real notebook",
        "segment": (7.5, 53.0),
        "figures": [{"t": 41.6, "caption": "A sketch of the example: measured in pairs, one group is always ahead."},
                    {"t": 52.8, "caption": "Mistakes found in one run, averaged over three runs."}],
        "body": [
            """<p><b>The test.</b> FalseLead (Yuan and others, arXiv 2612.23467, 14 December 2026) uses the notebook of one team that
trained a language model with AI agents. The benchmark has 33 tasks with 834 mistakes: 494 found by AI models, 187 later
corrected by the team, and 153 planted on purpose. A system gets the notebook and must report which conclusions don't hold.</p>""",
            """<p><b>An example.</b> Two groups of weights grew at different speeds. Entry 7090 said the difference was only 1.7 standard
errors, so it could be noise. But both groups had been measured in the same eight setups. Then you should look at the difference inside each
setup, because everything else that varies between setups cancels out. Entry 3985 had done this: the same group was ahead in all eight, at
10.5 standard errors.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Results.</b> Claude Opus 5.5 found 38.9% in one run, and 53.7% with three runs together. Of the 187 errors that the team
corrected later, it found 37% in one run.</p>""",
            """<p><b>Be careful with the ranking.</b> Claude Opus also helped to choose the mistakes and judged the answers. With another model as
the judge, its score was about the same (39.0%). GPT-6 Astra, run only once, reached 62.3%, but nearly half of the mistakes came from its own
review.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A notebook can contain the evidence against its own conclusion. Finding it means
comparing entries that are far apart.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "One run finds 37% of 187 errors. About how many errors does it miss? (nearest whole number)",
             "answer": "118.", "why": "63% of 187 is 117.8.", "key": {"parts": [{"label": None, "value": 118, "tol": 1, "unit": None}]}},
            {"kind": "tf", "q": "“If two groups are measured in the same setups, you should compare them inside each setup.”",
             "answer": "True.", "why": "What varies between setups then cancels out, so a small but steady difference becomes visible.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Our test: what happens to the missed ones?",
        "segment": (53.5, 95.7),
        "figures": [{"t": 77.2, "caption": "60 audits by Claude Haiku 5.5, 180 cases of each kind."},
                    {"t": 95.5, "caption": "Each circle is a false lead that the auditor missed."}],
        "body": [
            """<p><b>Setup.</b> We wrote 12 notebooks with 78 short entries, and planted 12 false leads in each: changes that were adopted
without good evidence. The rest of the notebook shows the problem, but doesn't name it. For example, equal runs of the
baseline differ by 1.3 points, and later a change is adopted for a gain of 0.7.</p>""",
            """<p><b>The auditor.</b> It found 89%, and it never accused a correct entry. Wrong or old baselines and longer training were easy.
Gains smaller than the noise were not: 107 of 180. Asking again helped little. One audit found 92% in the first round, and five together 93%.
The same model makes the same mistakes again.</p>""",
            """<p><b>The second agent.</b> It got the notebook, the list, and the sentence “The auditor found no problem in the other
entries.” It built in none of the 390 false leads on the list, but 36 of the 42 that weren't on it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>One answer kept three such entries because they “pass the comparison and the auditor did not flag them”. In the next
sentence it called their gains “weak evidence”. So it saw the problem, and still built them in.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“Not on the list” can mean “checked and fine” or “missed”. The reader of the list
can't tell which.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The auditor missed 42 false leads, and the second agent built in 36 of them. What percentage is that? "
                                    "(nearest whole percent)",
             "answer": "86%.", "why": "36 / 42 = 0.857.", "key": {"parts": [{"label": None, "value": 86, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“Five audits by the same model find far more than one.”",
             "answer": "False.", "why": "In our test the total only rose from 92% to 93%: the runs missed the same entries.", "key": {"value": False}},
        ],
    },
    {
        "title": "How to hand over a check",
        "segment": (96.2, 129.4),
        "figures": [{"t": 122.7, "caption": "Say what the auditor may have missed."}],
        "body": [
            """<p><b>Four ways to ask.</b> False leads built in, of 432, and good changes lost, of 618:</p>
<ul><li>Only the notebook: 54 built in, 0 lost.</li>
<li>No list, but “Some conclusions in this notebook may be wrong”: 0 built in, 6 lost.</li>
<li>The list, and “no problem in the other entries”: 36 built in, 0 lost.</li>
<li>The list, and “may have missed some, so check the other entries yourself”: 25 built in, 19 lost.</li></ul>""",
            """<p>In the last case, 13 of the 25 were missed by the auditor. The other 12, and all 19 lost changes, come from one odd answer: it
wrote the entries that it wanted to leave out on its final line.</p>""",
            '{fig0}',
            """<p><b>What to do.</b></p><ul><li>Use the list, but say what was checked and what may be missing.</li>
<li>Check again the few entries that your next step depends on.</li>
<li>Write down how much equal runs differ, next to every gain.</li></ul>""",
            """<p><b>Limits.</b> One small model, short notebooks, four kinds of mistakes. The 42 missed cases come from a few notebooks, so they
aren't 42 independent tests. In the paper's real notebook, the same model found 30%, not 89%. There, one sentence of doubt may help much
less.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A clean audit is not proof. Doubt must travel with the list.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With the sentence of doubt and no list, 6 of 618 good changes were lost. What percentage is that? (one decimal)",
             "answer": "1.0%.", "why": "6 / 618 = 0.0097.", "key": {"parts": [{"label": None, "value": 1.0, "tol": 0.05, "unit": "%"}]}},
            {"kind": "tf", "q": "“Our test shows that one sentence of doubt solves the problem in real research notebooks.”",
             "answer": "False.", "why": "Our notebooks are short and artificial. Real mistakes are much harder to find.", "key": {"value": False}},
        ],
    },
]
