"""Study guide content for Classic Machine Learning, episode 13: Tables Against Neural Networks.

Build:  python framework/study_guide.py classic-ml b13
Our numbers: code/b13_neural (31 Dec 2026). Data: UCI 275 and UCI 222, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 13",
    "title": "Tables Against Neural Networks",
    "tagline": "Can the new methods beat a forest?",
    "duration": "2:27",
    "intro": """<p>Neural networks are behind today's language models. But are they also the best choice for a table with a few thousand rows? We let a small network and two language models play against our forest: same
known hours, same test, same way to count the mistakes.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 3 (better columns), 5 (yes or no) and 9 (random forest). Code: <code>code/b13_neural</code>. Data: Bike Sharing (H. Fanaee-T) and Bank Marketing
(Moro, Rita, Cortez), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "A small network for a table",
        "segment": (7.5, 57.7),
        "figures": [{"t": 34.4, "caption": "Weights, cut at zero, and again."},
                    {"t": 56.6, "caption": "Better columns help. Network and forest are close."}],
        "body": [
            """<p><b>How it works.</b> Each unit of the first layer is like one of our lines: columns times weights, all added up. If the sum is below zero, it becomes zero. The second layer does the same with the results of
the first. The last step adds everything up to one number: the bikes.</p>""",
            """<p><b>Why cut at zero?</b> Without the cut, two layers of lines would only make another straight line. With the cut, the network can bend, and one column can change the effect of another.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> With the plain table, the best network was wrong by 44 on the trial weeks. With one column for each hour of a workday and of a free day, by 38. On the test weeks, the network has 39.7 and the
forest 41.3. The difference is 1.6 bikes, with a range from −0.4 to 3.7. Zero is inside, so there is no clear winner.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A network is many lines with a bend after each. On this table, it is about as good as a forest, if it gets good columns.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A unit has the weights 2 and −3. The columns are 4 and 5. What comes out after the cut at zero?",
             "answer": "0.", "why": "2 × 4 − 3 × 5 = −7. This is below zero, so it becomes 0.", "key": {"parts": [{"label": None, "value": 0, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Method A is better than B by 1.6. The range over days goes from −0.4 to 3.7. What can we say?",
             "options": ["A is clearly better", "B is clearly better", "There is no clear winner"],
             "answer": "C.", "why": "The range contains 0, so the difference can be luck.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "A language model reads the table",
        "segment": (57.7, 102.0),
        "figures": [{"t": 69.0, "caption": "Text in, 24 numbers out. This was one of its better days."},
                    {"t": 87.0, "caption": "Fourteen days, the same for everybody."}],
        "body": [
            """<p><b>No training.</b> We never change the language model. We write the last two weeks (336 hours) as text, then a new day without the bikes, and ask for 24 numbers. For each day we ask three times and take the
average.</p>""",
            """<p><b>The result.</b> The small model is wrong by 74, worse than the simple guess (60). The bigger one is wrong by 37, the network by 40, the forest by 43. But these are only 14 days, and the ranges are wide:
29 to 47 for the bigger model, 35 to 54 for the forest.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Does it remember?</b> The bike table is public, so the model may have seen it. We multiplied all known bikes by 1.7 and divided the answers by 1.7. The error stayed at 37. So the model uses the numbers in the
text and doesn't just repeat stored ones. It may still know how a city moves: rush hours, weekends, rain.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If a model may know your test, change the numbers in a way that you can undo, and look if it gets worse.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "All known bikes were multiplied by 1.7. The model answers 510. What is its guess on the normal scale?",
             "answer": "300.", "why": "510 / 1.7 = 300.", "key": {"parts": [{"label": None, "value": 300, "tol": 0.5, "unit": "bikes"}]}},
            {"kind": "tf", "q": "“The error stayed the same with ×1.7. So the model has certainly never seen this table.”",
             "answer": "False.", "why": "We only know that it doesn't simply repeat the stored numbers. It may still have learned from the table, or from similar ones.", "key": {"value": False}},
        ],
    },
    {
        "title": "The bank, and the price",
        "segment": (102.0, 144.0),
        "figures": [{"t": 117.0, "caption": "Who said yes? Three methods, no clear winner."},
                    {"t": 126.4, "caption": "Learning once, or paying for each answer."}],
        "body": [
            """<p><b>A fair number for yes or no.</b> Take one customer who said yes and one who said no. How often does the yes get the higher guess? This is called AUC. With pure luck it is 50%, and a perfect method has
100%.</p>""",
            """<p><b>The result.</b> On 600 later customers, the logistic regression from episode 5 has 69%, the network 68% and the bigger language model 71%. All differences can be luck.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The price.</b> The network learns in 0.7 seconds, and then its guesses are almost free. The bigger language model needs 6 seconds and 2.5 US cents for each day of bikes, every time. On the other side, it needs no
training and no special columns. That can be useful if you have only a few rows, or no time to build something.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If the errors are alike, look at the price, the time and how well you can explain the method.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A method gives every customer the same guess, and ties count half. What is its AUC?",
             "options": ["0%", "50%", "100%"],
             "answer": "B.", "why": "The guess says nothing about who is more likely to say yes. That's as good as throwing a coin.", "key": {"choice": 1}},
            {"kind": "number", "q": "One day of guesses costs 2.5 US cents. How many dollars do 200 days cost?",
             "answer": "5 dollars.", "why": "200 × 2.5 = 500 cents = 5 dollars.", "key": {"parts": [{"label": None, "value": 5, "tol": 0.01, "unit": "dollars"}]}},
        ],
    },
]
