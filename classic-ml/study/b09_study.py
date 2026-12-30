"""Study guide content for Classic Machine Learning, episode 9: Ask a Crowd.

Build:  python framework/study_guide.py classic-ml b09
Our numbers: code/b09_ask_a_crowd (30 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 9",
    "title": "Ask a Crowd",
    "tagline": "Two hundred bad trees, one good guess",
    "duration": "2:08",
    "intro": """<p>One deep tree learns by heart. It is wrong by 66 bikes an hour, more than a simple average. But the average of 200 such trees is wrong by only 41, and takes the first place on our
scoreboard. This works only if the trees make different mistakes. The method is called random forest.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 8 (decision trees and overfitting). Code: <code>code/b09_ask_a_crowd</code>. Data: Bike
Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0. The jar of sweets is an invented example.</div>""",
}

CONCEPTS = [
    {
        "title": "A crowd needs different opinions",
        "segment": (7.5, 53.5),
        "figures": [{"t": 28.9, "caption": "Copies don't help."},
                    {"t": 40.9, "caption": "Each tree learns from its own draw."}],
        "body": [
            """<p><b>Mistakes cancel out.</b> If one guess is too high and another one too low, their average is closer to the truth. But if all make the same mistake, the average makes it, too.</p>""",
            """<p><b>Copies.</b> A tree from the same data is always the same tree. Five of them are wrong by 58, exactly like one.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Different rows.</b> For each tree, we draw as many hours as the table has, and put each one back after the draw. Some come twice or more, and about 37% never come.</p>""",
            """<p><b>Different columns.</b> At each question, a tree may choose only between six of the eight columns, picked at random. With two columns, the forest was much worse (72 instead of 43 on
the trial weeks), because the hour was too often missing.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An average helps only when the mistakes are different. So we make the trees different on purpose.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Three trees guess 210, 260 and 280. The truth is 255. By how much is their average wrong?",
             "answer": "5.", "why": "(210 + 260 + 280) / 3 = 250, and 255 − 250 = 5. Alone, they are wrong by 45, 5 and 25.", "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "All trees of a forest are 20 bikes too low. What does the average do?",
             "options": ["It is 20 bikes too low", "It is exactly right", "It is 10 bikes too low"],
             "answer": "A.", "why": "The same mistake doesn't cancel out.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "From 66 to 41",
        "segment": (53.5, 88.7),
        "figures": [{"t": 68.7, "caption": "One hour: 12 of the trees, and the average of all 200."},
                    {"t": 88.0, "caption": "More trees help, then the curve gets flat."}],
        "body": [
            """<p><b>One hour.</b> On 19 September 2012 at 17:00, single trees say between 683 and 968 bikes. The average of all 200 is 858, the truth is 886.</p>""",
            """<p><b>All test weeks.</b> One tree of the forest is wrong by 66 bikes on average. That is worse than the simple average (58). Ten trees reach 44, and 200 trees 41.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>More trees are not dangerous.</b> More questions in one tree lead to overfitting. More trees in a forest only make the average steadier. After about 50 trees, it hardly changes. The price is
time.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Deep trees are bad alone and good together. More trees never made it clearly worse here.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A forest with 1,000 trees learns the known hours by heart much more than one with 100 trees, so it will be worse on new weeks.”",
             "answer": "False.", "why": "More trees make the average steadier. The depth of a tree is what makes it learn by heart.", "key": {"value": False}},
            {"kind": "number", "q": "One tree is wrong by 66 bikes, the forest by 41. By how many percent is the error smaller? (nearest whole percent)",
             "answer": "38%.", "why": "(66 − 41) / 66 = 0.379.", "key": {"parts": [{"label": None, "value": 38, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "First place, with a price",
        "segment": (88.7, 117.7),
        "figures": [{"t": 98.2, "caption": "The new scoreboard."},
                    {"t": 109.0, "caption": "What the forest can't do."}],
        "body": [
            """<p><b>The scoreboard.</b> The line with columns made by hand had 48. The forest has 41, with the plain table. It is better by 6 bikes (95% range: 3 to 10).</p>""",
            """<p><b>The price.</b> You can follow one tree with your finger. 200 deep trees nobody can read. And a forest can't guess more than the averages it has seen: its largest guess is 883, the busiest hour
had 977. On average, it is 10 bikes too low, because the rental was growing.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A trap for the test.</b> Each tree has hours that it never saw, so it is a known shortcut to test the forest on them. Here this gives an error of 25, which is far too good: the hour before and the hour
after are often in the table. This is the leak of episode 4. For a forecast, test on later weeks.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A random forest is strong with little preparation. You pay with time, and you can't read it.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You must explain to a customer in two sentences why the method said no. Which method makes this easiest?",
             "options": ["A small tree", "A forest with 200 deep trees", "A forest with 1,000 deep trees"],
             "answer": "A.", "why": "You can read its few questions aloud. For a forest, you need other tools (episode 12).", "key": {"choice": 0}},
            {"kind": "tf", "q": "“The forest has an error of 25 on hours that its trees never saw, so we can expect 25 next month.”",
             "answer": "False.", "why": "These hours have known neighbours. On later weeks, the error was 41.", "key": {"value": False}},
        ],
    },
]
