"""Study guide content for Classic Machine Learning, episode 10: Learn from the Mistakes.

Build:  python framework/study_guide.py classic-ml b10
Our numbers: code/b10_boosting (31 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 10",
    "title": "Learn from the Mistakes",
    "tagline": "Gradient boosting, tree after tree",
    "duration": "2:06",
    "intro": """<p>In a random forest, all trees work alone. In boosting, they work as a team: each new tree learns only what the others still do wrong. This lesson builds gradient boosting, shows why
small steps matter, and ends with a surprise on the scoreboard.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 8 and 9 (decision trees and the random forest). Code: <code>code/b10_boosting</code>. Data: Bike
Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "Guess the mistake",
        "segment": (7.5, 57.0),
        "figures": [{"t": 32.1, "caption": "The mistake is the next thing to learn."},
                    {"t": 56.3, "caption": "The same hour after 332 trees."}],
        "body": [
            """<p><b>The start.</b> The first guess for every hour is the average, 181 bikes. In our busy hour, the truth is 886, so the mistake is 705.</p>""",
            """<p><b>The next tree</b> doesn't learn the number of bikes. It learns the mistakes of all hours: true number minus guess. Then we add a part of its answer to the guess, and measure the mistakes
again.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Step by step.</b> With 3% of each answer, the guess for our hour goes to 326 after ten trees, 779 after 100, and 838 after 332.</p>""",
            """<p><b>Why “gradient”?</b> For the squared error, the mistake is the direction that makes the error smaller. So each tree is one small step of gradient descent, as in episode 2. But it changes the
guesses, not weights.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Boosting: grow a tree on the mistakes that are left, add a small part of its answer, repeat.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The guess is 200, the truth 300. The new tree guesses the mistake exactly. The step is 0.1. What is the new guess?",
             "answer": "210.", "why": "200 + 0.1 × 100 = 210.", "key": {"parts": [{"label": None, "value": 210, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "The guess for an hour is 150 bikes, the truth is 120. Which number does the next tree have to learn for this hour?",
             "options": ["120", "30", "−30"],
             "answer": "C.", "why": "True number minus guess: 120 − 150 = −30. Mistakes can be negative.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "Small steps, and when to stop",
        "segment": (57.0, 79.7),
        "figures": [{"t": 68.0, "caption": "Taking the whole answer: perfect on known hours, bad on the test."},
                    {"t": 79.0, "caption": "Small steps go lower, then slowly up."}],
        "body": [
            """<p><b>The whole answer.</b> With step 1, the error on known hours falls to 0. On the test weeks, it is best after two trees (56), and then goes up to 71. The team repairs accidents that never come
again.</p>""",
            """<p><b>Small steps.</b> With step 0.03, no single tree can do much harm. The error on the test weeks falls to about 43. The price is more trees.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Stop in time.</b> Also with small steps, the error slowly goes up again, to 47 with 1,500 trees. In a forest, more trees only make the average steadier. In boosting, more trees learn more details,
in the end the wrong ones. So we choose the number of trees on the trial weeks: 332.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Small steps are better than big ones, and the number of trees must be chosen on new data.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“In boosting and in a forest, more trees can never do any harm.”",
             "answer": "False.", "why": "For the forest, more trees did no harm. In boosting, they learn accidents in the end.", "key": {"value": False}},
            {"kind": "mc", "q": "You make the step three times smaller. What do you probably need?",
             "options": ["Fewer trees", "More trees", "The same number of trees"],
             "answer": "B.", "why": "Each tree adds less, so more of them are needed. On the trial weeks: 78 trees with step 0.1, 332 with 0.03.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "The best of many tries",
        "segment": (79.7, 116.5),
        "figures": [{"t": 101.1, "caption": "First on the trial weeks, not on the test weeks."},
                    {"t": 108.3, "caption": "One test is one test."}],
        "body": [
            """<p><b>Trial weeks.</b> We tried 20 settings, and the best one was wrong by 39 bikes. The forest had 43.</p>""",
            """<p><b>Test weeks.</b> There, boosting is wrong by 45, and the forest by 41. The forest is better by 3.6 bikes (95% range: 1.6 to 5.7). Against the line with columns made by hand (48), there is no
clear winner.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> If you try many settings and take the best one, a part of its good score is luck. This luck doesn't come back on new data. It is one possible reason here; the weather and the number of
rentals were also different. That is why we need a test that played no part in the choice.</p>""",
            """<p><b>Don't generalise.</b> This is one table. Boosting is a strong method for tables, and on other data it can win. Ours is also simpler than the versions in libraries.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The score that you used to choose is too good. Only the test, opened once, is fair.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "100 people each guess ten coin flips. The best one has nine right. What do you expect for this person's next ten flips?",
             "options": ["About nine right", "About five right", "About one right"],
             "answer": "B.", "why": "The best of 100 was lucky. For the next flips, it is a coin again.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“We should now try other settings until boosting beats the forest on the test weeks.”",
             "answer": "False.", "why": "Then the test weeks would become trial weeks, and their score would be too good, too.", "key": {"value": False}},
        ],
    },
]
