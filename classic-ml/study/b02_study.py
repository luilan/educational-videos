"""Study guide content for Classic Machine Learning, episode 2: The Best Straight Line.

Build:  python framework/study_guide.py classic-ml b02
Our numbers: code/b02_straight_line (30 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 2",
    "title": "The Best Straight Line",
    "tagline": "Can it beat a simple average?",
    "duration": "2:16",
    "intro": """<p>Linear regression is one of the oldest methods for learning from data. It finds the best straight line, and with more columns, the best
weight for each column. On our bike table it loses clearly: it is wrong by 155 bikes an hour, and the simple average from episode 1 by 58. The method is
fine. The columns are the problem.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the simple guess). Foundations episode 10 (slopes and gradients) helps. Code:
<code>code/b02_straight_line</code>. Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "What makes a line the best one",
        "segment": (7.5, 56.4),
        "figures": [{"t": 29.6, "caption": "Two numbers: the start and the slope."},
                    {"t": 40.8, "caption": "The best line has the smallest red area."}],
        "body": [
            """<p><b>Two numbers.</b> A line is a rule: guess = start + slope × temperature. Our best line starts at 51 bikes for 0 degrees, and each degree adds
about 8 bikes. For 20 degrees it says 51 + 8 × 20 = 211.</p>""",
            """<p><b>Squares.</b> For each hour, we measure the distance between the dot and the line, and square it. The best line has the smallest sum. A
distance of 10 counts 100, a distance of 20 counts 400. So one big mistake is worse than two that are half as big.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Step by step.</b> Gradient descent starts with a flat line at zero. It looks in which direction the error gets smaller, and changes both numbers a
little. After 12 steps, the squared error was already within 1% of the best.</p>""",
            """<p><b>At once.</b> For a line, there is also a shorter way. Where the error is smallest, its slope is zero. This gives an equation,
X<sup>T</sup>X w = X<sup>T</sup>y, and the computer solves it in one step. Both ways gave the same weights. For most neural networks, no such equation
exists, so they need the steps.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The best line is the one with the smallest sum of squared distances. You can solve for it, or walk
to it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A line starts at 51 bikes, and each degree adds 8. What does it say for 25 degrees?",
             "answer": "251.", "why": "51 + 8 × 25 = 251.", "key": {"parts": [{"label": None, "value": 251, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "The distances of three dots to a line are 1, 2 and 5. What is the sum of the squares?",
             "answer": "30.", "why": "1 + 4 + 25 = 30. The dot with distance 5 gives most of it.", "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "More columns, and still too bad",
        "segment": (56.4, 96.5),
        "figures": [{"t": 83.2, "caption": "More columns help, but not enough."},
                    {"t": 96.1, "caption": "The line can't have two peaks."}],
        "body": [
            """<p><b>A weight for each column.</b> With more columns, the rule gets longer: start + weight × temperature + weight × hour + weight × workday, and so
on. It is still called linear regression.</p>""",
            """<p><b>The scoreboard.</b> With temperature alone, the error is 185. With all columns it is 155, and with only the last eight weeks 151. The simple guess
from episode 1 is wrong by 58.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> The hour is a number from 0 to 23, and it gets one weight: about 7 bikes for each hour. So 23:00 gets 7 × 23 = 161 bikes more than
midnight. But people ride to work at eight and home at five, and at night they sleep. No single weight can make two peaks.</p>""",
            """<p><b>Not every problem is the growth.</b> With the date as a column, the line sees that the rental grows. It is then too low by 42 bikes on average, not by 106.
But the error stays almost the same, because the shape of the day is still wrong.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A line can only use a column in one way: more of it means always more, or always less.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The hour has the weight 7. How many more bikes does the line guess for 18:00 than for 8:00, if all other columns are the same?",
             "answer": "70.", "why": "The hours differ by 10, and 10 × 7 = 70.", "key": {"parts": [{"label": None, "value": 70, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Why can't the line show the two peaks of a workday?",
             "options": ["It had too little data", "Gradient descent stopped too early", "The hour has only one weight, so its effect goes only up or only down"],
             "answer": "C.", "why": "Both ways of solving gave the same line, and there were 14,731 hours of data.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "Weights can fool you",
        "segment": (96.5, 126.8),
        "figures": [{"t": 108.6, "caption": "The weight says plus, the averages say minus."},
                    {"t": 126.6, "caption": "The whole method in three lines."}],
        "body": [
            """<p><b>A strange weight.</b> In the line on recent data, each step of worse weather adds 36 bikes. Do people like rain? No. In the same weeks, clear hours had 289
bikes on average, misty ones 277, and hours with light rain 265.</p>""",
            """<p><b>Shared work.</b> The table also has humidity, and it is often high when the weather is bad. Its weight is negative and does a part of the work,
so the weather column is left to correct the rest. When we took humidity away, the weather's weight fell from 36 to 19. With the weather as the only column, it was
−12.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>What a weight tells you.</b> It says how the guess changes when this column changes and all the others stay the same. It doesn't say what
happens in the world, and it can change when you add or remove another column.</p>""",
            """<p><b>Losing is a result.</b> Our first learning method lost to an average. Without episode 1, we could have been happy with “155 is better than
199”.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A weight belongs to the whole set of columns. It is not a cause.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The weather has the weight +36, so bad weather makes people rent more bikes.”",
             "answer": "False.", "why": "On its own, worse weather came with fewer bikes. The weight depends on the other columns.", "key": {"value": False}},
            {"kind": "number", "q": "By how many bikes an hour is the line with all columns (155) worse than the simple guess (58)?",
             "answer": "97.", "why": "155 − 58 = 97.", "key": {"parts": [{"label": None, "value": 97, "tol": 0, "unit": None}]}},
        ],
    },
]
