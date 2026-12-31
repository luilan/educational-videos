"""Study guide content for Why? Cause and Effect, episode 4: Flip a Coin.

Build:  python framework/study_guide.py cause-effect w04
Our numbers: code/w04_flip_a_coin (31 Dec 2026). The school is made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 4",
    "title": "Flip a Coin",
    "tagline": "How to stop a cause that nobody measured",
    "duration": "1:54",
    "intro": """<p>In episode 2, we could only repair what somebody had written down. A coin can do more: it also removes causes that nobody measured, or even thought of. This episode shows why, and how to break it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (the hidden third, and “holding something equal”). The school in this episode is made up, so we know the truth: the app brings 3 points. Code:
<code>code/w04_flip_a_coin</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "When people choose",
        "segment": (7.5, 54.9),
        "figures": [{"t": 34.7, "caption": "100 pupils choose. Those with more drive take the app."},
                    {"t": 54.5, "caption": "Holding three things equal helps, but not enough."}],
        "body": [
            """<p><b>The app group is different from the start.</b> Pupils with a lot of drive like to take the app. They would also have better scores without it. So the difference is 12 points, although the app brings only 3.</p>""",
            """<p><b>Can we repair it?</b> We hold sleep, books at home and age equal. The 12 becomes 8. It helps because sleep and books go together with drive a little. But drive itself isn't in the table, so most of the error stays.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>This trap has a name: <b>self-selection</b>. The people who choose something are often different from those who don't.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If people choose for themselves, you compare different people, not only different choices.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "People who go to the opera live longer. What should you think of first?",
             "options": ["Music makes the heart strong", "Opera visitors are different, for example richer", "Theaters have good air"],
             "answer": "B.", "why": "They chose to go. Money and health may differ from the start.", "key": {"choice": 1}},
            {"kind": "number", "q": "In our school, the difference is 12 points and the app brings 3. How many points come from the different pupils?",
             "answer": "9.", "why": "12 − 3 = 9.", "key": {"parts": [{"label": None, "value": 9, "tol": 0, "unit": "points"}]}},
        ],
    },
    {
        "title": "The coin knows nothing",
        "segment": (54.9, 78.0),
        "figures": [{"t": 63.0, "caption": "The same 100 pupils, sorted by a coin."},
                    {"t": 72.6, "caption": "The groups are alike, in everything."}],
        "body": [
            """<p><b>A blind choice.</b> The coin doesn't know who has drive. So both groups get about the same mix. And it doesn't know about sleep, books, age or shoe size either.</p>""",
            """<p><b>The result.</b> Typically 3 points, which is the truth. Nobody had to measure drive, and nobody had to know that it exists.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>This is called a <b>randomized experiment</b>. Many tests of new medicines work like this, and also many tests of websites, where it's called an A/B test.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Chance makes the groups alike, also in things that nobody thought of. What is different afterwards comes from the treatment, or from luck.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which way to choose the app group is as good as a coin?",
             "options": ["The first 50 pupils who arrive in the morning", "All pupils of the best class", "50 names, drawn from a hat with all names"],
             "answer": "C.", "why": "The hat knows nothing about the pupils. Those who arrive first may be different.", "key": {"choice": 2}},
            {"kind": "tf", "q": "“With a coin, you must know all the hidden causes before you start.”",
             "answer": "False.", "why": "That's its strength: it balances them without knowing them.", "key": {"value": False}},
        ],
    },
    {
        "title": "Two ways to break it",
        "segment": (78.0, 110.5),
        "figures": [{"t": 87.7, "caption": "With 20 pupils, almost anything can happen."},
                    {"t": 104.3, "caption": "Compare the groups as the coin made them."}],
        "body": [
            """<p><b>Too few pupils.</b> Throw a coin ten times, and you can easily get seven heads. With 20 pupils, one group can get much more drive by luck. In 25% of our small schools, the good app even looks harmful. With 1,000 pupils, that
didn't happen in 2,000 schools.</p>""",
            """<p><b>Not obeying the coin.</b> Half of the app group never opens the app. If you now count only those who did, you're back to choosing: they are the ones with drive. The difference is 9 points.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>As the coin said.</b> Compare everybody who was offered the app with everybody who wasn't: 1.5 points. Half of them used it, and it brings 3. This number answers a useful question: what happens if we offer the app?</p>""",
            """<div class="box key"><b class="t">Key idea</b>Use enough people, and compare the groups exactly as the coin made them.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A coin decides who gets a sports course. The course brings 8 points, but only a quarter of the group goes there. How many points do you expect if you compare the groups as the coin made them?",
             "answer": "2.", "why": "A quarter of 8 = 2.", "key": {"parts": [{"label": None, "value": 2, "tol": 0, "unit": "points"}]}},
            {"kind": "mc", "q": "In a medicine test with a coin, many sick people stop taking the pills. The company removes them from the results. What's the problem?",
             "options": ["None, they didn't take the pills", "The two groups aren't alike any more", "The test has too many people"],
             "answer": "B.", "why": "The ones who stay may be the healthier ones. That's choosing again.", "key": {"choice": 1}},
        ],
    },
]
