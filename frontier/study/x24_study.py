"""Study guide content for The Frontier, episode 24: Test the Lesson.

Build:  python framework/study_guide.py frontier x24
Paper numbers: arXiv 2612.27408 (16 Dec 2026), Tables I, III and IV, Figure 2. Our numbers: code/x24_test_the_lesson (22 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 24",
    "title": "Test the Lesson",
    "tagline": "When should an AI trust its own experience?",
    "duration": "2:21",
    "intro": """<p>Many agents write down lessons from finished work and use them later. But a lesson from one case may be luck. A paper from
December 2026 tests every lesson on other cases before the agent may use it. In our small test, using all lessons gave 46% right answers, and
using only the lessons that passed 8 tests gave 75%. Showing the agent the test cases themselves gave 82%.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 11 (retrieval) and 12 (managed notes) of this series help. Code and
all answers: <code>code/x24_test_the_lesson</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Experience is not evidence",
        "segment": (7.5, 46.2),
        "figures": [{"t": 17.2, "caption": "One repair, one lesson. Was the lamp the reason?"},
                    {"t": 45.8, "caption": "The paper: 25 of 88 lessons may be used."}],
        "body": [
            """<p><b>The problem.</b> In one case, many things are true at the same time. The lamp was red, the machine was old, and it stood in
the kitchen. When a new part helps, the case doesn't tell you which of these signs mattered.</p>""",
            """<p><b>The paper.</b> Xu and others (arXiv 2612.27408, 16 December 2026, a preprint) work with an agent that asks simulated patients up to
12 questions and then names the illness. From 1,000 finished cases it made 88 lessons about a good first question. Each lesson was
then tried on other patients, with and without the lesson. A lesson can turn a wrong answer into a right one (it helps), or a right
one into a wrong one (it harms).</p>""",
            """<p><b>The result.</b> 25 lessons were allowed, 22 were blocked, and for 41 there was not enough evidence. On 500 new cases, the agent was
right in 55.1% without memory, 56.1% with all lessons, and 61.9% with only the allowed ones. The gain over “all lessons” is 5.8 points, with a
likely range from 2.3 to 9.3.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>A finished case gives you an idea for a rule. Other cases show whether the rule is
true.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A lesson is tried on 20 other cases. It turns 6 wrong answers into right ones, and 2 right answers into wrong "
                                    "ones. How many more right answers are there with the lesson?",
             "answer": "4.", "why": "6 − 2 = 4.", "key": {"parts": [{"label": None, "value": 4, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“In the paper, all lessons that weren't allowed were shown to be harmful.”",
             "answer": "False.", "why": "22 were blocked because of bad results. For 41, there wasn't enough evidence yet.", "key": {"value": False}},
        ],
    },
    {
        "title": "How many tests are enough?",
        "segment": (46.7, 99.1),
        "figures": [{"t": 79.4, "caption": "Two tests: 14 useless lessons pass by luck (red)."},
                    {"t": 98.8, "caption": "Eight tests, and the control with random lessons."}],
        "body": [
            """<p><b>Our repair shop.</b> A machine has five signs, and one of three parts is broken. In each shop, one sign really tells you the part, in
85% of the cases. The other four mean nothing. Claude Haiku 5.5 got 15 lessons per shop, each from a single case. In 12 shops, only 29 of 180
lessons stated the real rule.</p>""",
            """<p><b>All lessons</b> gave 46% right, against 35% without any. The agent has the good lessons, but it can't see which ones they
are.</p>""",
            """<p><b>Two tests.</b> A useless lesson is right in about 1 of 3 cases. So it is right twice in a row in about 1 of 9. With 151 bad lessons,
that is enough for many lucky ones: 34 lessons passed, and 14 of them were useless.</p>""",
            """<p><b>Eight tests, at least six right.</b> Now 27 lessons passed, and only one was useless. The agent got 75% right. With 27 lessons drawn
at random, it got 35%. So the test made the difference, not the shorter list.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>The more lessons you test, the more of them pass by luck. A short test isn't enough for a
long list.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A useless lesson is right in 1 of 3 cases. You test 90 useless lessons on 2 cases each. How many do you expect to be "
                                    "right both times?",
             "answer": "10.", "why": "1/3 × 1/3 = 1/9, and 90 / 9 = 10.", "key": {"parts": [{"label": None, "value": 10, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“The test with random lessons shows that a shorter list alone was enough to improve the answers.”",
             "answer": "False.", "why": "With equally many random lessons, the agent was only as good as without lessons (35%).", "key": {"value": False}},
        ],
    },
    {
        "title": "Keep the cases, too",
        "segment": (99.6, 131.1),
        "figures": [{"t": 112.8, "caption": "All six conditions. Blue: the 48 finished cases, without any lessons."}],
        "body": [
            """<p><b>The surprise.</b> Testing costs extra cases. So a fair question is: what if the agent simply sees those cases? With the 48 finished
cases of the shop in its prompt, and no lessons, it was right in 82%. Knowing the real rule would give 87%.</p>""",
            """<p><b>One reason.</b> Of 36 lessons about the sign that mattered, 7 came from an unlucky case and named the wrong part. The test
can block such a lesson, but it can't write the right one. The cases still contain that information.</p>""",
            '{fig0}',
            """<p><b>What to do in your own agent.</b></p><ul><li>Mark a new lesson as “not tested”, and store the case it came from.</li><li>Try it on
other cases, not on the case that produced it. Fix the pass mark before you look.</li><li>Keep the finished cases. If they fit in the prompt, try
them without lessons first.</li></ul>""",
            """<p><b>Limits.</b> Our shop is tiny. With thousands of cases, they don't fit in a prompt, and short lessons become more useful. The paper used one model
and simulated patients, and it didn't test the cases themselves as a memory. Its allowed lessons still turned about 27 right answers into wrong ones in 500
cases, while they repaired about 60. The authors say that this isn't ready for use with patients.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A test removes bad lessons. Only more cases, or a fresh look at the old ones, give you the good ones
that are missing.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The agent was right in 196 of 240 repairs with the cases, and in 180 with the tested lessons. How many percentage points is the "
                                    "difference? (one decimal)",
             "answer": "6.7.", "why": "16 / 240 = 0.0667.", "key": {"parts": [{"label": None, "value": 6.7, "tol": 0.1, "unit": None}]}},
            {"kind": "tf", "q": "“A lesson should be tested on the case that it came from.”",
             "answer": "False.", "why": "It always fits that case. Only other cases can show that it is wrong.", "key": {"value": False}},
        ],
    },
]
