"""Study guide content for Why? Cause and Effect, episode 14: The Whole Detective.

Build:  python framework/study_guide.py cause-effect w14
Our numbers: code/w14_detective (1 Jan 2027). All cases are made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 14",
    "title": "The Whole Detective",
    "tagline": "Six cases, and a truth that nobody knows yet",
    "duration": "2:28",
    "intro": """<p>The last episode of this series. A program draws six cases by chance and locks the true answers away. We write down our plan, give our answers, and only then open the truth.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> the traps from episodes 2 to 12. The six cases are made up, and the points and visitors in them too. Plan, data, answers and truth:
<code>code/w14_detective</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "First the plan, then the truth",
        "segment": (17.7, 31.3),
        "figures": [{"t": 30.4, "caption": "The four steps, in this order."},
                    {"t": 104.3, "caption": "The open truth next to the quick answers and ours."}],
        "body": [
            """<p><b>Why a plan first?</b> Whoever knows the answer can always find a method that fits it. So we put the plan online before: which method for which kind of case, and when to say “can't tell”.</p>""",
            """<p><b>The fingerprint.</b> A short code, computed from the file with the truth (SHA-256). If one letter of the file changes, the code is a different one. So everybody can check that we didn't change the truth afterwards, and the code doesn't tell what is in the file.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>What was not hidden:</b> we wrote the program ourselves. We knew the six kinds of cases and their traps. Only the true effects were hidden. In real life, nobody tells you which trap it is, and there's no file with the truth.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Decide how you will look before you see the result.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "What does the fingerprint show?",
             "options": ["That our answers are right", "That the truth was not changed after the plan went online", "How big the effects are"],
             "answer": "B.", "why": "It only fits the unchanged file. It says nothing about what is in the file, or about our answers.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“We tried four methods and show the one with the clearest result. That's as good as a plan made before.”",
             "answer": "False.", "why": "With several tries, one looks good by chance alone. That's the trap with the twenty apps.", "key": {"value": False}},
        ],
    },
    {
        "title": "Six cases",
        "segment": (31.3, 105.2),
        "figures": [{"t": 43.1, "caption": "The tea: good sleepers choose it more often."},
                    {"t": 76.7, "caption": "The free bus: the gap was already growing."}],
        "body": [
            """<table><tr><th>Case</th><th>Trap</th><th>Quick answer</th><th>Our answer</th><th>Truth</th></tr>
<tr><td>Tea</td><td>people choose it themselves</td><td>−2</td><td>−8</td><td>−8</td></tr>
<tr><td>Course</td><td>almost half stop early</td><td>no clear effect</td><td>no clear effect</td><td>0</td></tr>
<tr><td>App</td><td>the best of twenty</td><td>no clear effect</td><td>no clear effect</td><td>0</td></tr>
<tr><td>Coach</td><td>only the worst shops get one</td><td>+21</td><td>+6</td><td>+8</td></tr>
<tr><td>Free bus</td><td>the gap was already growing</td><td>+49</td><td>can't tell</td><td>+15</td></tr>
<tr><td>Vitamin</td><td>own choice, nothing known from before</td><td>+6</td><td>can't tell</td><td>0</td></tr></table>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Our answers are ranges.</b> For the coach, we said 3 to 10, and the truth is 7.8. All four of our ranges hold the truth. The quick ranges hold it in two of six cases.</p>""",
            """<p><b>Can't tell</b> is an answer, too. With the twin town, we would have got 33 for the bus, and the truth is 15. With the vitamin, the quick answer finds an effect where there is none.</p>""",
            """<div class="box key"><b class="t">Key idea</b>When the data can't answer the question, the honest answer is: we can't tell.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The quick answer for the free bus is 49 visitors, the truth is 15. How many visitors too many is that?",
             "answer": "34.", "why": "49 − 15 = 34. The town was growing faster than its twin anyway.", "key": {"parts": [{"label": None, "value": 34, "tol": 0, "unit": "visitors"}]}},
            {"kind": "mc", "q": "What would have helped with the vitamin?",
             "options": ["A coin that decides who gets it", "More people who choose it themselves", "A longer questionnaire about how good it tastes"],
             "answer": "A.", "why": "With a coin, both groups are alike at the start. More people who choose themselves make the same mistake more exact.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "Skill or luck?",
        "segment": (105.2, 137.8),
        "figures": [{"t": 128.0, "caption": "12,000 new cases: how often the verdict is right."},
                    {"t": 136.9, "caption": "The questions of a detective."}],
        "body": [
            """<p><b>The quick answers were right, too:</b> in five of our six cases, they say correctly “works”, “harms” or “no clear effect”. Only the sizes were often far off. Six cases are too few to see who is better.</p>""",
            """<p><b>So we drew 12,000 new cases,</b> 2,000 of each kind. In about half of them, the true effect is zero. The quick verdict is right in 50%. Ours is right in 95% of the cases where we give one. In 24%, we say that we can't tell.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Our weakest case is the bus.</b> We check if the gap to the twin town was already growing. But this check doesn't see every false twin. There, our range holds the truth in only 80% of the cases, and not in 95%.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Who decided who gets it? Who is missing? How often did they look? What was different before? And compared with what?</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Out of 12,000 cases, we say “can't tell” in 24%. In how many cases do we give an answer?",
             "answer": "About 9,120.", "why": "100% − 24% = 76%, and 76% of 12,000 is 9,120.", "key": {"parts": [{"label": None, "value": 9120, "tol": 60, "unit": "cases"}]}},
            {"kind": "mc", "q": "“Our best customers all use our app. So the app makes customers buy more.” What's the best first question?",
             "options": ["How many stars does the app have?", "Who decided who uses the app?", "Is the app free?"],
             "answer": "B.", "why": "Good customers install the app themselves. They may have bought more before they had it.", "key": {"choice": 1}},
        ],
    },
]
