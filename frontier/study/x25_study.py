"""Study guide content for The Frontier, episode 25: Which Step Was It?

Build:  python framework/study_guide.py frontier x25
Paper numbers: arXiv 2612.25716 (16 Dec 2026), Table 5, Figure 4, section 5.1. Our numbers: code/x25_which_step (22 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 25",
    "title": "Which Step Was It?",
    "tagline": "Can an AI explain its own failure?",
    "duration": "2:14",
    "intro": """<p>Many agents improve by reading their failed work and naming the mistake. A paper from December 2026 found that small models
name it hardly better than random order. In our test, Claude Haiku 5.5 found the guilty step at once in 5 of 60 cases from the failed run alone, and in
60 of 60 when it also saw 12 earlier runs. Simple counting found it in 59.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 8 (rewriting the harness) and 24 (testing lessons) of this series help.
Code and all answers: <code>code/x25_which_step</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "An explanation can be a guess",
        "segment": (7.5, 73.1),
        "figures": [{"t": 38.8, "caption": "The paper: average number of tries."},
                    {"t": 62.5, "caption": "Our test: blamed (yellow) and guilty (red)."}],
        "body": [
            """<p><b>The paper.</b> Zhao and others (arXiv 2612.25716, 16 December 2026, a preprint) took 60 failed runs from a simulated science lab
that could be repaired with a small change. They tried the possible changes one by one. In random order, it took 4.37 tries on average. When
the small model Qwen2.5-7B read the failed run and ranked the changes, it took 4.23. When it named the faulty step, it even took 6.30.</p>""",
            """<p>The paper's own method needed 3.57. A small extra program reads the inner state of the model, and it has learned from the results of many runs which
steps lead to failure. Every change is kept only if a new run confirms it.</p>""",
            """<p><b>Our test.</b> A made-up workshop makes glue in 8 steps. One setting of one step, drawn at random, spoils the glue. Claude Haiku
5.5 saw one failed run and put the steps in the order in which it would change them. It needed 4.7 tries; random order needs 4.5.</p>""",
            """<p><b>Sensible, but not true.</b> It blamed the heating first in 53 of 60 workshops, because heat often spoils things. The heating was guilty
in 6. It knew that it wasn't sure, but it still gave its first choice 39% on average. It was right in 8%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>One failed run often can't show which step was wrong. The model then tells you what usually
goes wrong, not what went wrong here.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A process has 5 steps, and exactly one is guilty. You try them in random order. How many tries do you need on average?",
             "answer": "3.", "why": "(1 + 2 + 3 + 4 + 5) / 5 = 3.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“The model blamed the heating so often because it was guilty in most workshops.”",
             "answer": "False.", "why": "It was guilty in only 6 of 60. The model used its general knowledge about heat.", "key": {"value": False}},
        ],
    },
    {
        "title": "Where it shows, and where it starts",
        "segment": (73.6, 85.2),
        "figures": [{"t": 84.8, "caption": "The glue looks grey after step 6, but step 4 was the cause."}],
        "body": [
            """<p><b>A clue.</b> Next, the model also saw after which step the glue first looked grey. We told it that this can be some steps later than the
cause. Now 17 of 60 first tries were right, and it needed 3.1 tries.</p>""",
            """<p><b>What it did.</b> In 43 of 60 workshops, it started with the grey step itself. That is a sensible start: this step was guilty in 24. But then
it often went back to its favourite, the heating. If you simply go back step by step from the grey one, you need only 2.0 tries.</p>""",
            '{fig0}',
            """<p><b>In real work.</b> An agent's program stops in step 9 because a file is empty. The file was written in step 3. If the agent repairs
step 9, the message disappears, but the mistake is still there.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The step where you see the problem limits the search: the cause can't be later. But it can be
earlier.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A process has 10 steps. The problem first shows up after step 4. How many steps can be the cause?",
             "answer": "4.", "why": "Steps 1 to 4. Later steps hadn't happened yet.", "key": {"parts": [{"label": None, "value": 4, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“If an error message appears in step 9, the mistake must be in step 9.”",
             "answer": "False.", "why": "An earlier step can have caused it.", "key": {"value": False}},
        ],
    },
    {
        "title": "Compare many runs",
        "segment": (85.7, 124.6),
        "figures": [{"t": 103.8, "caption": "First try right, out of 60 workshops."}],
        "body": [
            """<p><b>Twelve earlier runs.</b> Then the model saw the failed run and 12 earlier ones, with all settings and results. Its first choice was right in 60 of 60
workshops. Now the information was there: runs with the guilty setting failed, and most of the others didn't.</p>""",
            """<p><b>Counting is enough.</b> For each step, compare how often this setting failed and how often the other one did. The largest difference is
your suspect. This was right in 59 of 60, without any AI. In calculated workshops, it is right in 41% with 2 earlier runs, 70% with 4, and 93% with 8.</p>""",
            '{fig0}',
            """<p><b>What to do in your own agent.</b></p><ul><li>Save the settings and the result of every run, also the good ones.</li><li>Compare before you
ask for an explanation.</li><li>Change one thing, run it again, and keep the change only if it works.</li></ul>""",
            """<p><b>Limits.</b> Our rules are random, so knowledge about real glue can't help. In real work, a log with an error message can point straight to
the cause. We didn't test that. If two settings only do harm together, simple counting can miss them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Good runs are evidence, too. Without them, you can't see what was different.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With the lid on, 6 of 8 runs failed. With the lid off, 1 of 4 failed. What is the difference, in percentage points?",
             "answer": "50.", "why": "75% − 25% = 50.", "key": {"parts": [{"label": None, "value": 50, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“If you want to find the cause of failures, it is enough to save the failed runs.”",
             "answer": "False.", "why": "You need the good runs to see which settings also work.", "key": {"value": False}},
        ],
    },
]
