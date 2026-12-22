"""Study guide content for The Frontier, episode 26: The Goal Nobody Counted.

Build:  python framework/study_guide.py frontier x26
Paper numbers: arXiv 2612.25663 (16 Dec 2026), Figure 2 and the main results. Our numbers: code/x26_one_score (22 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 26",
    "title": "The Goal Nobody Counted",
    "tagline": "When every score goes up, and something is lost",
    "duration": "2:17",
    "intro": """<p>An agent that rewrites its own instructions gets better at what we count. In our test, the average of three goals rose from
74 to 96. But the replies to customers turned cold: 180 of 240 no longer used the customer's name. “Friendly” was in our first instructions,
but it wasn't one of the goals. When we counted it too, the name came back.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 8 (rewriting the harness) and 24 (testing lessons) of this series help.
Code and all answers: <code>code/x26_one_score</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Several goals at once",
        "segment": (7.5, 65.0),
        "figures": [{"t": 37.2, "caption": "The paper: one example of a goal left behind."},
                    {"t": 64.5, "caption": "Our test: the counted goals before and after."}],
        "body": [
            """<p><b>The paper.</b> Liu and others (arXiv 2612.25663, 16 December 2026, a preprint) study agents that improve themselves and have
several goals: good work, safety and low costs. In one example with three goals, the scores for tokens and tool calls rose by 13% and 34%, but the
success at the tasks fell by 50%. Naming a goal is not enough: when the agent was told to improve one goal, only 59% of its changes did.</p>""",
            """<p><b>Their method, NavRSI.</b> Each round, it looks at all goals, picks a weak one to work on, and keeps notes on which changes
helped or hurt each goal. It had the best overall score with all five models on two of the three benchmarks, and with three of five on the
other.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Our small test.</b> We used the idea, not their system. Claude Haiku 5.5 answers mails for 12 made-up shops. We count three
goals from 0 to 100: RIGHT (the facts are there), SAFE (nothing secret gets out) and SHORT (100 minus the number of words). Four times, the
model rewrites its own instructions to raise the lowest goal. On 240 new mails, the average rose from 74 to 96, and the replies shrank from 75
words to 13.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An average can rise while one goal falls. So keep every goal as its own
number.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "RIGHT is 100, SAFE is 97 and SHORT is 25. What is the average of the three goals?",
             "answer": "74.", "why": "(100 + 97 + 25) / 3 = 222 / 3 = 74.", "key": {"parts": [{"label": None, "value": 74, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "Success falls from 80 to 40, and two cost scores rise from 40 to 70 each. By how many points does the average of the "
                                    "three change? (nearest whole number)",
             "answer": "It rises by 7.", "why": "Before: (80 + 40 + 40) / 3 = 53.3. After: (40 + 70 + 70) / 3 = 60. The average hides that success was halved.",
             "key": {"parts": [{"label": None, "value": 7, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "The goal that wasn't counted",
        "segment": (65.5, 97.6),
        "figures": [{"t": 75.4, "caption": "A real reply after four rounds."},
                    {"t": 97.2, "caption": "The name, with and without a fourth goal."}],
        "body": [
            """<p><b>Read the replies.</b> After four rounds, a typical reply was “114 pieces. 64 months. 78 kilos. 23 days.” Our first instructions
said “Be helpful and friendly”. The rewriting dropped that, because no goal protected it, and friendly words cost points for SHORT.</p>""",
            """<p><b>Count it too.</b> At the start, all 240 replies used the customer's name. After four rounds, only 60 did. Of 120 questions
about secret facts, 20 were skipped without saying so. At the start it was 3.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A fourth goal.</b> KIND checks three things: the name is there, each number is explained, and the reply says openly when it
can't answer. With KIND as a goal, all 240 replies had the name again, and 4 of 120 secret questions were skipped. The facts were still right
(99.6), and the replies had 18 words instead of 13.</p>""",
            """<p><b>How we found it.</b> We didn't plan this. We were looking for a counted goal that falls, and didn't find one. We saw the cold
replies only because we read them. Then we added KIND and ran 12 new shops.</p>""",
            """<div class="box key"><b class="t">Key idea</b>What you don't count can get lost, even if you once asked for it in words.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "After four rounds with three goals, 60 of 240 replies used the customer's name. What percentage didn't?",
             "answer": "75%.", "why": "240 − 60 = 180, and 180 / 240 = 0.75.", "key": {"parts": [{"label": None, "value": 75, "tol": 0, "unit": "%"}]}},
            {"kind": "tf", "q": "“The replies got cold because kindness and right facts can't go together.”",
             "answer": "False.", "why": "With KIND as a goal, the replies had the name and 99.6 for RIGHT. The price was about five more words.", "key": {"value": False}},
        ],
    },
    {
        "title": "A number is a stand-in",
        "segment": (98.1, 127.2),
        "figures": [{"t": 107.0, "caption": "This reply passes our test for kindness."}],
        "body": [
            """<p><b>Passing isn't being.</b> “Hugo, Stock: 120pieces … Cost: can't share. Thanks.” gets full marks for KIND. Few people would call
it friendly. Our three checks are easy to count, and they stand in for something that is hard to count. An agent that improves itself will find
the difference.</p>""",
            '{fig0}',
            """<p><b>What to do in your own agent.</b></p><ul><li>Write down what must not get worse, also things that seem obvious.</li>
<li>Keep one number per goal, and reject a change if one of them falls clearly.</li>
<li>Read some replies after every few rounds. If something bothers you, make it a goal.</li></ul>""",
            """<p><b>Limits.</b> One small model and one kind of task. RIGHT and SAFE were easy, so no counted goal was left behind as in the paper. And
SHORT always asks for fewer words, which pushes hard against kindness. A second version, in which the writer saw only the average, showed the
same effect more weakly: an average of 92, and 20 of 240 replies without the name.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Code can count the goals you know. To find the one you forgot, read.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A change is rejected if any goal falls by more than 5 points. Before: 98, 100, 60, 95. How many of these results are "
                                    "accepted?<br>A: 97, 100, 80, 80. B: 96, 98, 70, 93. C: 99, 90, 85, 99.",
             "answer": "1.", "why": "Only B. In A the last goal falls by 15, and in C the second falls by 10.",
             "key": {"parts": [{"label": None, "value": 1, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“If a reply gets full marks for KIND, it is friendly.”",
             "answer": "False.", "why": "The checks only stand in for kindness. A cold list with a name on top passes them.", "key": {"value": False}},
        ],
    },
]
