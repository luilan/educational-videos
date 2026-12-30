"""Study guide content for Classic Machine Learning, episode 5: Yes or No.

Build:  python framework/study_guide.py classic-ml b05
Our numbers: code/b05_yes_or_no (30 Dec 2026). Data: UCI 222, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 5",
    "title": "Yes or No",
    "tagline": "From a number to a probability",
    "duration": "2:16",
    "intro": """<p>Many questions have only two answers: yes or no. Logistic regression answers them with a probability. We build it from the straight line of episode 2, teach it
with the customers of a bank, and then check something that is easy to forget: if it says 12%, do 12% really say yes?</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (columns × weights) and episode 4 (no leaks, split by time). Code: <code>code/b05_yes_or_no</code>. Data: Bank
Marketing (S. Moro, P. Rita, P. Cortez), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "Squash the sum",
        "segment": (7.5, 43.5),
        "figures": [{"t": 26.6, "caption": "The straight line goes below zero."},
                    {"t": 42.4, "caption": "The same sum, squashed into 0 to 100%."}],
        "body": [
            """<p><b>The line fails.</b> With yes = 1 and no = 0, we can use the best straight line again. But it doesn't know that a probability must be between 0 and 1. For 84 of
9,042 new customers, it goes below zero. The smallest guess is about −2%.</p>""",
            """<p><b>The curve.</b> We take the same sum z, columns times weights, and squash it: p = 1 / (1 + e<sup>−z</sup>). A sum of 0 gives 50%, 5 gives 99%, and −5
gives 1%. The curve never reaches 0 or 100%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The name.</b> This is logistic regression. In spite of the name, it is used for yes-or-no questions.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Columns times weights gives a sum. The curve turns this sum into a probability.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "The sum for a customer is 0. What does logistic regression say?",
             "options": ["0%", "50%", "100%"],
             "answer": "B.", "why": "1 / (1 + e⁰) = 1 / 2.", "key": {"choice": 1}},
            {"kind": "number", "q": "The sum is 2. What is the probability in percent? (e⁻² = 0.135; nearest whole percent)",
             "answer": "88%.", "why": "1 / 1.135 = 0.881.", "key": {"parts": [{"label": None, "value": 88, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "Learn from the penalty",
        "segment": (43.5, 69.7),
        "figures": [{"t": 57.9, "caption": "Sure and wrong is expensive."},
                    {"t": 68.9, "caption": "Two customers, two probabilities."}],
        "body": [
            """<p><b>The penalty.</b> It is −ln of the probability that we gave to the real answer. We said 90% yes: if the customer says yes, the penalty is −ln 0.9 = 0.1. If the
customer says no, it is −ln 0.1 = 2.3. This is called log loss.</p>""",
            """<p><b>Small steps.</b> There is no formula for the best weights this time, so we use gradient descent. The slope looks exactly like in episode 2: columns
times (guess − truth).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Two customers.</b> The manager said yes to an earlier offer, and gets 44%. The other customer has a housing loan and never got an offer before: 2%. In the
end, both said no. That doesn't make 44% wrong: it means that more than half of such customers say no.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The weights make the penalty as small as possible. A guess that is sure and wrong costs the most.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The method says 80% yes, and the customer says no. What is the penalty? (ln 0.2 = −1.61)",
             "answer": "1.61.", "why": "The real answer, no, got 20%. −ln 0.2 = 1.61.", "key": {"parts": [{"label": None, "value": 1.61, "tol": 0.02, "unit": None}]}},
            {"kind": "tf", "q": "“The method said 44%, and the customer said no. So the method was wrong.”",
             "answer": "False.", "why": "With 44%, a no is even more likely than a yes. You can only check a probability with many customers.", "key": {"value": False}},
        ],
    },
    {
        "title": "Is the percentage true?",
        "segment": (69.7, 126.6),
        "figures": [{"t": 82.3, "caption": "Same months: guess and truth agree."},
                    {"t": 95.4, "caption": "Later months: all guesses are too low."}],
        "body": [
            """<p><b>The check.</b> Put customers with about the same guess into one group, and count how many said yes. For new customers from the same months, it fits: 12%
guessed, 12% real. This is called calibration.</p>""",
            """<p><b>Later months.</b> Then 32% of the customers said yes, not 7%. The method can't know that. Where it says 13%, 37% say yes.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The order survives.</b> Among the 904 customers with the highest guesses, 623 said yes. By chance, it would be 286. The straight line finds 622, so for the
order alone, we don't need the curve.</p>""",
            """<p><b>Repair it.</b> If you know the new share of yes, add one number to every sum, so that the average is right. In our test, this gives 16% → 16%, 28% → 28% and
62% → 62%. But you learn the new share only after some calls.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A good order and true percentages are two different things. Check both, and check them again when the world changes.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The method gives 12% to each of 500 customers. If it is well calibrated, about how many of them say yes?",
             "answer": "60.", "why": "12% of 500 = 60.", "key": {"parts": [{"label": None, "value": 60, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "The bank only wants to know whom to call first. What matters most?",
             "options": ["The order of the guesses", "That the percentages are exactly true", "That no guess is under 5%"],
             "answer": "A.", "why": "To choose the first 904, only the order counts. For planning how many will say yes, the bank needs true percentages.", "key": {"choice": 0}},
        ],
    },
]
