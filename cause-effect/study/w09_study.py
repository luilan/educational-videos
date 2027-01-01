"""Study guide content for Why? Cause and Effect, episode 9: Only the Survivors.

Build:  python framework/study_guide.py cause-effect w09
Our numbers: code/w09_survivors (1 Jan 2027). Planes and shops are made up; the question is from Abraham Wald, 1943.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 9",
    "title": "Only the Survivors",
    "tagline": "What you see is what's left",
    "duration": "2:15",
    "intro": """<p>Planes come home with few holes in the engine. So is the engine safe? This episode shows how the things you can't see turn the answer around, in the air and in stories about winners.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing special. The planes and the shops are made up, and we set the rules ourselves. The question is real: Abraham Wald worked on it in 1943. Code:
<code>code/w09_survivors</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "The holes you don't see",
        "segment": (17.5, 64.4),
        "figures": [{"t": 41.7, "caption": "The 70 planes that came home: few holes in the engine."},
                    {"t": 53.2, "caption": "The 50 that didn't: here are the missing holes."}],
        "body": [
            """<p><b>The world.</b> Bullets hit all four areas equally often. A hit in the engine brings the plane down in half of the cases, any other hit in 5%.</p>""",
            """<p><b>What we see.</b> Of 120 planes, 70 come home. We count 45 holes in the cockpit, 51 in the wings, 45 in the tail, and only 29 in the engine.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>What's missing.</b> The other 50 planes have 61 holes in the engine. Nobody at home can count them.</p>""",
            """<p><b>The test.</b> Without armor, 61% of 200,000 planes come home. With armor on the wings it's 63%, on the engine 74%.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A place with few holes on the planes at home can be the most dangerous one.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "All areas are hit equally often. In all planes together, the wings have 90 holes. The planes at home have 30 holes in the engine. About how many engine holes are in the lost planes?",
             "answer": "60.", "why": "The engine must also have about 90 holes. 90 − 30 = 60.", "key": {"parts": [{"label": None, "value": 60, "tol": 0, "unit": "holes"}]}},
            {"kind": "mc", "q": "Helmets are given to soldiers. Afterwards, the hospital treats more head injuries than before. What's a good explanation?",
             "options": ["Helmets cause injuries", "More soldiers with a head injury survive and reach the hospital", "Soldiers forget to wear them"],
             "answer": "B.", "why": "The hospital only sees people who are alive. Count the dead, too, before you judge the helmet.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Only winners in the magazine",
        "segment": (64.4, 106.4),
        "figures": [{"t": 87.7, "caption": "The best shops are bold. Most closed shops are bold, too."},
                    {"t": 105.7, "caption": "Everybody who started, and only the shops that are left."}],
        "body": [
            """<p><b>The magazine</b> looks at the 100 best of 10,000 shops. All of them are bold. So should you be bold?</p>""",
            """<p><b>Everybody.</b> After ten years, 77% of the bold shops have closed, and 3% of the careful ones. From a start of 100, a bold shop ends with 48 on average, a careful one with 99. (A closed shop counts as 0.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Even the average misleads</b> if you only ask the shops that are left: there, the bold ones have 209 and the careful ones 102.</p>""",
            """<p><b>Why?</b> Being bold makes big winners and many losers. The losers close, and nobody asks them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>What winners have in common may also be what most losers have in common.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Ten bold shops start. Eight close and have 0. Two end with 300 each. What's the average of all ten?",
             "answer": "60.", "why": "2 × 300 = 600, and 600 / 10 = 60. The two that are left have 300, which looks much better.", "key": {"parts": [{"label": None, "value": 60, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“All of the 100 best shops are bold. So a bold shop has a better chance than a careful one.”",
             "answer": "False.", "why": "It doesn't follow. You also need to know how many bold shops started and what happened to them.", "key": {"value": False}},
        ],
    },
    {
        "title": "Start at the beginning",
        "segment": (106.4, 125.7),
        "figures": [{"t": 115.9, "caption": "The repair, and the question to ask."},
                    {"t": 125.0, "caption": "Old buildings, old songs."}],
        "body": [
            """<p><b>The repair.</b> Don't start with the ones at the end. Take everybody who started, and count what happened to them.</p>""",
            """<p><b>If you can't see them,</b> ask who is missing, and why. If they're missing by chance, it's less of a problem. If they're missing because of the thing you study, as with the engine, the picture is wrong.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>In everyday life.</b> Old buildings look solid, also because the weak ones fell down. Old songs sound good, also because nobody plays the bad ones.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Ask: who is missing here, and why?</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You want to know if a language course works. Whom do you ask?",
             "options": ["Everybody who finished it", "Everybody who started it", "The ten best speakers"],
             "answer": "B.", "why": "People who learned nothing often stop early. If you only ask those who finished, the course looks too good.", "key": {"choice": 1}},
            {"kind": "number", "q": "200 people start a course. 50 finish it, and 40 of them pass the test. Nobody else passes. What percent of all who started pass?",
             "answer": "20%.", "why": "40 of 200 is 20%. The advert could say: 80% of those who finished!", "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": "%"}]}},
        ],
    },
]
