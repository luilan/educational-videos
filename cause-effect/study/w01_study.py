"""Study guide content for Why? Cause and Effect, episode 1: Two Lines Go Up.

Build:  python framework/study_guide.py cause-effect w01
Our numbers: code/w01_two_lines (31 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 1",
    "title": "Two Lines Go Up",
    "tagline": "Is there a link, or only chance?",
    "duration": "2:18",
    "intro": """<p>Two lines rise and fall together. It looks like one explains the other. But lines that add up their past, like prices, populations or sales, often look related by pure chance. This episode shows how often that
happens, and two simple checks.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing. You only need to know that a correlation of 1 means “exactly together”, 0 means “no straight-line link” and −1 means “exactly opposite”. Code:
<code>code/w01_two_lines</code>. Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "Lines made of chance",
        "segment": (7.5, 65.8),
        "figures": [{"t": 40.7, "caption": "Our first twelve pairs. None of them has a real link."},
                    {"t": 64.9, "caption": "More steps don't help."}],
        "body": [
            """<p><b>A chance walk.</b> Every step is a random number, up or down, and starts where the last one ended. So the line adds up all of its past. It has long rises and long falls, although nobody planned them.</p>""",
            """<p><b>Two walks.</b> We make two of them, and neither knows about the other. In 40% of 20,000 pairs, the correlation is stronger than 0.5. If each point is new and nothing is added up (noise), this happens in less than 1% of
the pairs with 50 points.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why doesn't more data help?</b> Normally, 1,000 points are 1,000 pieces of evidence. In a walk, each point is almost the same as the one before. So 1,000 steps are still one story with a few long rises and falls, and
two such stories often fit by chance.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If a line adds up its past, a high correlation with another such line means very little.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which of these lines is most like a chance walk?",
             "options": ["The result of a dice, thrown again and again", "The total number of points in a long dice game", "The day of the week"],
             "answer": "B.", "why": "The total adds up all earlier throws. Single throws are noise: each one is new.", "key": {"choice": 1}},
            {"kind": "number", "q": "You compare 50 pairs of chance walks. In about how many pairs do you expect a correlation stronger than 0.5?",
             "answer": "20.", "why": "40% of 50 = 20.", "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": "pairs"}]}},
        ],
    },
    {
        "title": "If you search, you find",
        "segment": (65.8, 104.1),
        "figures": [{"t": 79.5, "caption": "The best of 1,000 chance lines, in the year where we searched."},
                    {"t": 92.7, "caption": "The same search, repeated 1,000 times."}],
        "body": [
            """<p><b>The hunt.</b> We take real numbers: bikes rented in Washington in each month of 2011. Then we make 1,000 chance lines and keep the best one. It fits very well: typically 0.96.</p>""",
            """<p><b>The next year.</b> The line was chosen because it fits 2011. It knows nothing about bikes. In 2012, its correlation is typically 0.02, so nothing is left.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>In real life,</b> nobody says “I tried 1,000 lines”. You only see the winner. So ask: how many things did they compare before they found this one?</p>""",
            """<p><b>A real link holds.</b> The temperature has a correlation of 0.93 with the bikes in 2011, and 0.91 in 2012.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The best of many is good by luck. Only new data shows if there's more.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A website compares the birth rate of a town with 5,000 other numbers and shows the best match: 0.97. What does this tell you?",
             "options": ["The two things are linked", "Almost nothing: the best of 5,000 is always high", "One of them causes the other"],
             "answer": "B.", "why": "With so many tries, a very good match appears by chance.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“The line fits 2011 so well that it doesn't need a test on 2012.”",
             "answer": "False.", "why": "It was chosen because it fits 2011. So 2011 can't be the test.", "key": {"value": False}},
        ],
    },
    {
        "title": "Two checks, and a warning",
        "segment": (104.1, 135.2),
        "figures": [{"t": 116.4, "caption": "Check the changes, and check on new data."},
                    {"t": 123.5, "caption": "What is left is a link, not yet a cause."}],
        "body": [
            """<p><b>Check 1: the changes.</b> Don't compare the levels, compare the steps: how much did it change from one month to the next? For our chance walks with 50 steps, the false links over 0.5 go from 40% to less than 0.1%. With very
few points, chance can still win: with 12 steps, about 12% are left.</p>""",
            """<p><b>Check 2: new data.</b> Test the link on a time or a place that wasn't used for the search.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The warning.</b> If a link survives, then chance is a bad explanation. But there are others. Maybe a third thing moves both. That's the next episode.</p>""",
            """<div class="box key"><b class="t">Key idea</b>First ask: is it chance? Only then ask: is it a cause?</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The sales of a shop are 100, 130, 120. What is the second change?",
             "answer": "−10.", "why": "120 − 130 = −10. The first change was +30.", "key": {"parts": [{"label": None, "value": -10, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "A link holds in the changes and in new data. What do you know now?",
             "options": ["One thing causes the other", "Chance is a bad explanation", "Nothing at all"],
             "answer": "B.", "why": "The link is probably real. The reason for it can still be a third thing.", "key": {"choice": 1}},
        ],
    },
]
