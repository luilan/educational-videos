"""Study guide content for Classic Machine Learning, episode 1: Beat the Average.

Build:  python framework/study_guide.py classic-ml b01
Our numbers: code/b01_beat_the_average (30 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 1",
    "title": "Beat the Average",
    "tagline": "How good is good? Ask a simple guess first",
    "duration": "2:14",
    "intro": """<p>“Our forecast is wrong by only 70 bikes an hour.” Is that good? Nobody can say, without a simple guess to compare it with. In this
episode we make such guesses for a real bike rental. The first is wrong by 199 bikes an hour, the best by 58, and none of them uses a learning
method. From now on, 58 is the number to beat.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Foundations episode 14 (train and validation data) helps. Code:
<code>code/b01_beat_the_average</code>. Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "A baseline makes a number mean something",
        "segment": (7.5, 41.5),
        "figures": [{"t": 28.2, "caption": "Each method has to beat the one before."},
                    {"t": 41.3, "caption": "Learn from the past, test on later weeks."}],
        "body": [
            """<p><b>Baseline.</b> A baseline is a simple guess that needs almost no work. A new method is only useful if it is better. Without a baseline, an
error of 70 is just a number.</p>""",
            """<p><b>The table.</b> A bike rental in Washington, 2011 and 2012. Each row is one hour: the date, the hour, workday or not, the weather, and how
many bikes were rented. We want to guess the last column.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Split by time.</b> We use the hours until 10 September 2012 to make our guesses. Then we test on the next eight weeks. We don't mix the
hours at random, because a real forecast can't know the future. The last eight weeks of the table stay closed until the end of the
series.</p>""",
            """<p><b>The error.</b> For each hour, we take the distance between the guess and the truth. The average of these distances is the error. If we guess
100 and 130 bikes and the truth is 110 and 100, the distances are 10 and 30, and the error is 20.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An error is good or bad only when you compare it with a simple guess on the same test.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The guesses for three hours are 50, 200 and 300 bikes. The truth is 40, 230 and 320. What is the average error?",
             "answer": "20.", "why": "The distances are 10, 30 and 20. (10 + 30 + 20) / 3 = 20.", "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“For a fair test of a forecast, we can pick the test hours at random from both years.”",
             "answer": "False.", "why": "Then the method could learn from hours after the test hours. In real life, it can't see the future.", "key": {"value": False}},
        ],
    },
    {
        "title": "Better groups, and less past",
        "segment": (41.5, 85.5),
        "figures": [{"t": 64.2, "caption": "One average for each hour: the right shape, but too low."},
                    {"t": 85.3, "caption": "Only the last eight weeks: much closer."}],
        "body": [
            """<p><b>One average.</b> The average of all past hours is 181 bikes. As a guess for every hour, it is wrong by 199. It says 181 also at four in the
morning, when about 8 bikes are rented on a workday.</p>""",
            """<p><b>Groups.</b> So we make groups: one for each hour, and separate ones for workdays and free days. The guess is the average of the group. Now the
error is 118.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Too low.</b> The guess has the right shape, but it is 108 bikes too low on average. The rental grew: from 73 bikes an hour at the start of
2011 to 281 in the summer of 2012. The average gives the same weight to both.</p>""",
            """<p><b>Forget.</b> We use only the last eight weeks before the test. The guess is now only 3 bikes too low on average, and the error falls to 58.
More data is not always better. Old data can describe a world that is gone.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If the world changes, recent data can be better than all data.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The error fell from 118 to 58. By what percentage did it fall? (nearest whole percent)",
             "answer": "51%.", "why": "(118 − 58) / 118 = 60 / 118 = 0.508.", "key": {"parts": [{"label": None, "value": 51, "tol": 0.5, "unit": "%"}]}},
            {"kind": "mc", "q": "Why was the average of all past hours too low?",
             "options": ["The test weeks had more free days", "The rental grew, and the average still included the quiet first year", "The hours were in the wrong groups"],
             "answer": "B.", "why": "In early 2011, only 73 bikes an hour were rented.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Two simple guesses, and what they can't see",
        "segment": (85.5, 118.2),
        "figures": [{"t": 104.3, "caption": "The company is worse than two simple guesses."},
                    {"t": 118.0, "caption": "After the hurricane, the average is far too high."}],
        "body": [
            """<p><b>Last week.</b> Another simple guess: the same hour, one week ago. It is wrong by 62. Is 58 really better than 62? We drew the 56 test days
again and again, and looked at the difference each time. It was between −4 and 12 bikes in 95% of the draws. Zero is in this range, so we can't
say which guess is better.</p>""",
            """<p><b>The company.</b> Its 70 bikes would be worse than both. (The company is made up, but the question is not: always ask what the simplest guess
gives on the same test.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Blind.</b> On 30 October 2012, a hurricane had just passed. For five in the afternoon, the guess was 807 bikes. The truth was 124. An average
doesn't know about rain or storms. The table has columns for the weather, and the next methods can use them.</p>""",
            """<p><b>Limits.</b> This is one city and one autumn. We chose the eight weeks before the test, and didn't try other lengths. If we tried many lengths on the
test weeks and kept the best one, 58 would look better than it is.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A small difference between two errors can be chance. Look at the range before you name a
winner.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many bikes too high was the guess for 30 October, 17:00?",
             "answer": "683.", "why": "807 − 124 = 683.", "key": {"parts": [{"label": None, "value": 683, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“58 is smaller than 62, so the first guess is certainly the better one.”",
             "answer": "False.", "why": "With other test days, the difference could also go the other way: the range is −4 to 12.", "key": {"value": False}},
        ],
    },
]
