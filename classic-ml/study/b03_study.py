"""Study guide content for Classic Machine Learning, episode 3: Give It Better Columns.

Build:  python framework/study_guide.py classic-ml b03
Our numbers: code/b03_better_columns (30 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 3",
    "title": "Give It Better Columns",
    "tagline": "The same method, a better table",
    "duration": "2:24",
    "intro": """<p>In episode 2, linear regression lost clearly. Now we keep the method and change only the table: each hour gets its own column, then its own
growth, and the weather gets columns for each part of the day. The error falls from 155 to 48 bikes an hour, and beats the simple guess (58). This work is called
feature engineering.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 and 2. Code: <code>code/b03_better_columns</code>. Data: Bike Sharing (H. Fanaee-T), UCI
Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "One column for each value",
        "segment": (7.5, 45.3),
        "figures": [{"t": 31.6, "caption": "A number becomes many columns with 0 and 1."},
                    {"t": 44.9, "caption": "Workdays and free days need their own hours."}],
        "body": [
            """<p><b>The problem.</b> As a number, the hour has one weight, so later always means more bikes (or always fewer). But 8 o'clock isn't “more” than 7 o'clock. It is
another kind of hour.</p>""",
            """<p><b>The solution.</b> We make 24 columns, one for each hour. In each row, the right one is 1 and all others are 0. This is called one-hot encoding. Now
each hour has its own weight, and the error falls from 155 to 110.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Columns that work together.</b> On workdays there are two peaks, at 8 and at 17 o'clock. On free days there is one, in the early afternoon. One weight for “8
o'clock” can't be right for both. So we make a column for each pair: 24 hours × 2 kinds of day = 48 columns. The error is now 88.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If a number is really a name, give each value its own column. If two columns depend on each other, give each pair
its own column.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "You want one column for each pair of weekday (7) and hour (24). How many columns is that?",
             "answer": "168.", "why": "7 × 24 = 168.", "key": {"parts": [{"label": None, "value": 168, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Which of these columns needs one column for each value most?",
             "options": ["The temperature in degrees", "The number of a bike station (1 to 300)", "The length of a trip in minutes"],
             "answer": "B.", "why": "The number of a station is only a name. Station 200 isn't twice as much as station 100.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Growth and weather, hour by hour",
        "segment": (45.3, 91.6),
        "figures": [{"t": 62.2, "caption": "The rush hours grow, the night doesn't."},
                    {"t": 82.8, "caption": "Now the line follows both peaks."}],
        "body": [
            """<p><b>Growth.</b> We multiply each of the 48 columns by the date. So each hour has a start weight and a growth weight. For 8 o'clock on workdays, the
growth is 68 bikes in 100 days. For 3 o'clock at night, it is about zero. The error is 52, and for the first time we beat the simple guess.</p>""",
            """<p><b>Weather.</b> In the same way, the weather gets columns for each part of the day. When it rains, the line takes away 7 bikes at night, but 105 between 16 and 20
o'clock. The error is 48.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Still a line?</b> Yes. The guess is still a sum: column × weight, for all 126 weights. It can make curves and peaks because the columns
have them.</p>""",
            """<p><b>Where it helps.</b> In the 94 test hours with rain or snow, the simple guess is wrong by 129 bikes, and our line by 68. In all other hours, the difference is
small: 52 and 46.</p>""",
            """<div class="box key"><b class="t">Key idea</b>To let an effect depend on something else, multiply the two columns.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "For 8 o'clock, the line adds 68 bikes in 100 days. How many bikes does it add in 250 days?",
             "answer": "170.", "why": "2.5 × 68 = 170.", "key": {"parts": [{"label": None, "value": 170, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "By what percentage is the error in the rain smaller with our line (68) than with the simple guess (129)? (nearest whole percent)",
             "answer": "47%.", "why": "(129 − 68) / 129 = 61 / 129 = 0.473.", "key": {"parts": [{"label": None, "value": 47, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "Choose without looking at the test",
        "segment": (91.6, 134.4),
        "figures": [{"t": 103.1, "caption": "With growth in the table, forgetting hurts."},
                    {"t": 115.5, "caption": "Choose on the trial weeks, then open the test."}],
        "body": [
            """<p><b>Forgetting hurts now.</b> In episode 1, using only the last eight weeks halved the error. Here, it makes the error bigger: 66 instead of 48. The table
now explains the growth, so the old hours fit again, and 126 weights need many examples.</p>""",
            """<p><b>The trial weeks.</b> We tried many tables. If we compared them on the test weeks, we would keep the one that fits these weeks best, partly by luck. So we compared
them on eight earlier weeks. There, the best table was wrong by 39, and the simple guess by 44. Only then did we open the test: 48 against 58.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Is it chance?</b> We drew the test days again 2,000 times. Our line was better by 5 to 16 bikes in 95% of the draws. Zero is not in this range.</p>""",
            """<p><b>Not quite fair.</b> The line knows the real weather of each hour. A real forecast for next week has only a weather forecast, so it would be a bit worse. And
no table helped with the hurricane: for 17 o'clock the line said 472 bikes, and the truth was 124.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Try things on a trial period. Open the test when you have decided.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“We should compare all our ideas on the test weeks and keep the best one, because the test shows the truth.”",
             "answer": "False.", "why": "Then the winner is partly lucky, and its error looks smaller than it really is. Compare ideas on a trial period.", "key": {"value": False}},
            {"kind": "tf", "q": "“More old data always makes a model worse when the world changes.”",
             "answer": "False.", "why": "With growth as a column, the whole past gave 48 and the last eight weeks 66. It depends on whether the model can describe the change.", "key": {"value": False}},
        ],
    },
]
