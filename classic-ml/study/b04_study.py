"""Study guide content for Classic Machine Learning, episode 4: Too Good to Be True.

Build:  python framework/study_guide.py classic-ml b04
Our numbers: code/b04_too_good (30 Dec 2026). Data: UCI 275 and UCI 222, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 4",
    "title": "Too Good to Be True",
    "tagline": "When the table knows the answer",
    "duration": "2:10",
    "intro": """<p>A model can have a perfect score and be worth nothing. This happens when the table contains something that you couldn't know in real life. It is called
leakage. We make three leaks on purpose: a column that contains the answer, a test that lets the method see the future, and a column that is filled in too late.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 to 3. Code: <code>code/b04_too_good</code>. Data: Bike Sharing (H. Fanaee-T) and Bank
Marketing (S. Moro, P. Rita, P. Cortez), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "The answer in a column",
        "segment": (7.5, 38.3),
        "figures": [{"t": 29.6, "caption": "Two columns that add up to the answer."},
                    {"t": 37.9, "caption": "With one of them, the error is 15."}],
        "body": [
            """<p><b>Zero.</b> The bike table has two columns that we left out until now: the rentals by people with a subscription, and by people without one. When we add both to our
line, the error falls from 48 to 0. But the sum of these two columns is the number that we want to guess.</p>""",
            """<p><b>Leakage.</b> Before the hour is over, nobody knows these numbers. A forecast for tomorrow can't use them. The answer has leaked into the table.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A small leak is worse.</b> With only the first column, the error is 15. This is also a leak, but it doesn't look like one. If you see 0, you look for a
mistake. If you see 15, you might be proud.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Leakage: the table contains something that you can't know when you have to guess.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In one hour, 240 bikes were rented by people with a subscription and 55 by others. What is the answer that the two columns give away?",
             "answer": "295.", "why": "240 + 55 = 295 rentals in this hour.", "key": {"parts": [{"label": None, "value": 295, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "You want to guess in the morning how much ice cream a shop will sell today. Which column is a leak?",
             "options": ["The weekday", "The weather forecast for today", "The number of ice cream cones used today"],
             "answer": "C.", "why": "The cones are counted in the evening, and they almost tell you the sales.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "A test that shows the future",
        "segment": (38.3, 61.3),
        "figures": [{"t": 49.2, "caption": "Each test hour has known neighbours."},
                    {"t": 60.9, "caption": "Great on a random test, useless on later weeks."}],
        "body": [
            """<p><b>A stupid method.</b> It learns nothing about weather or workdays. It takes the hour before and the hour after, and guesses the average.</p>""",
            """<p><b>A random test.</b> If we pick the test hours at random, most of them have known neighbours on both sides. The method is wrong by only 38 bikes. That
looks better than our honest line on later weeks (48).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Later weeks.</b> A real forecast is about hours that come after everything we know. There, the same method is wrong by 229 bikes, because the only neighbour is
the last known hour, and it says the same number for eight weeks.</p>""",
            """<p><b>Test as you will use it.</b> If you want to guess the future, test on the future. If you want to guess for new customers, test on customers that the
method has never seen.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The test must look like real use. For a forecast, split by time.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The hour before had 200 bikes, the hour after 320. What does the stupid method guess?",
             "answer": "260.", "why": "(200 + 320) / 2 = 260.", "key": {"parts": [{"label": None, "value": 260, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“A random split is always wrong.”",
             "answer": "False.", "why": "It is fine when the rows don't depend on each other and time doesn't matter. For a forecast, it shows the future.", "key": {"value": False}},
        ],
    },
    {
        "title": "A column from the future",
        "segment": (61.3, 120.4),
        "figures": [{"t": 84.5, "caption": "The length says a lot, but only after the call."},
                    {"t": 93.3, "caption": "One question for each column."}],
        "body": [
            """<p><b>The bank.</b> A bank in Portugal called 45,211 customers and offered them a product. Under one minute, 0.2% said yes. Over ten minutes, 48%. So the
length of the call is a very good sign.</p>""",
            """<p><b>Too late.</b> But the bank wants to decide whom to call. To know the length, it has to call. When the method is used, this column is still empty.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>How strong is it?</b> We ordered 9,043 later customers with linear regression, and looked at the first 904. By chance, 286 of them would say yes. With everything that the
bank knows before the call, it was 631. With only the length of the call, it was 599. One column that nobody can know is almost as good as all the honest ones
together.</p>""",
            """<p><b>Warning signs.</b> The score jumps after a small change, or it is much better than everything before. Our own line has a small leak, too: it uses the real
weather, not the forecast. If you can't avoid a leak, say it.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Ask for each column: do I know this at the moment when I have to guess?</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Of the first 904 customers, 631 said yes with the honest columns. What percentage is that? (nearest whole percent)",
             "answer": "70%.", "why": "631 / 904 = 0.698.", "key": {"parts": [{"label": None, "value": 70, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“Long calls make people say yes, so the bank should simply talk longer.”",
             "answer": "False.", "why": "We don't know that. It can also be the other way round: people who are interested talk longer.", "key": {"value": False}},
        ],
    },
]
