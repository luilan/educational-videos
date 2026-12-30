"""Study guide content for Classic Machine Learning, episode 8: Twenty Questions.

Build:  python framework/study_guide.py classic-ml b08
Our numbers: code/b08_twenty_questions (30 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 8",
    "title": "Twenty Questions",
    "tagline": "Decision trees, and when to stop asking",
    "duration": "1:57",
    "intro": """<p>A decision tree asks yes-or-no questions about a row of the table, one after the other, and then gives an answer. It finds the questions by itself. This lesson shows how, and why
a tree that makes no mistakes on the known data is not the best one.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 to 3 (the scoreboard for the bikes, and the trial weeks). Code: <code>code/b08_twenty_questions</code>. Data: Bike
Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "The best question first",
        "segment": (7.5, 48.8),
        "figures": [{"t": 37.3, "caption": "The first question, and how it is found."},
                    {"t": 48.1, "caption": "Two questions, four answers."}],
        "body": [
            """<p><b>One question.</b> “Is it before 6:30 in the morning?” splits the 14,731 known hours into two groups. The averages are 31 and 242 bikes. If we guess the average of the group, we
are much better than with one average for all hours (181).</p>""",
            """<p><b>The search.</b> The method tries every column with every limit, and keeps the question that gives the smallest squared error. Then it does the same in each
group.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The answer</b> of a tree is the average of the last group. The tree of the picture says 360 bikes for every hour after 6:30, from 12 March 2012 on. More questions make the answer finer.</p>""",
            """<p><b>No scaling, no new columns.</b> A question only needs “smaller or larger”. So the units don't matter, and an hour can stay a number: two questions can cut out the
rush hour.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A tree picks the question that helps most right now, splits the data, and repeats this in each part.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Look at the tree with two questions. How many bikes does it guess for 10 May 2012 at 9:00 in the morning?",
             "answer": "360.", "why": "Before 6:30? No. Before 12 March 2012? No. The average of this group is 360.", "key": {"parts": [{"label": None, "value": 360, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "A tree asks at most 3 questions for each row. How many different answers can it have at most?",
             "answer": "8.", "why": "Each question doubles the number of groups: 2 × 2 × 2 = 8.", "key": {"parts": [{"label": None, "value": 8, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Learning by heart",
        "segment": (48.8, 71.9),
        "figures": [{"t": 57.0, "caption": "On known hours, more questions are always better."},
                    {"t": 71.2, "caption": "On new weeks, they aren't."}],
        "body": [
            """<p><b>Known hours.</b> With each question, the error on the known hours falls. With 30 questions, it is 0: almost every hour has its own group.</p>""",
            """<p><b>New weeks.</b> There, the error falls from 142 to 47 with ten questions, and then goes up to 57. A group with one hour repeats what happened in this one hour, with all its accidents. This is
called overfitting.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Too few questions</b> are bad, too. A tree with one question makes large errors everywhere. This is called underfitting.</p>""",
            """<p><b>Choose the depth</b> on data that the tree hasn't seen, but not on the test. We used eight trial weeks before the test weeks.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An error of 0 on known data says nothing. Choose the depth on new data.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Three trees. Which one do you take?",
             "options": ["Known data 0, new data 57", "Known data 28, new data 47", "Known data 97, new data 142"],
             "answer": "B.", "why": "Only the error on new data counts. A learned by heart, C asks too few questions.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“The deepest tree has no error on the known hours, so it has understood the bike rental best.”",
             "answer": "False.", "why": "It has only stored the known hours. On new weeks, a smaller tree is better.", "key": {"value": False}},
        ],
    },
    {
        "title": "How good is one tree?",
        "segment": (71.9, 109.5),
        "figures": [{"t": 88.2, "caption": "The scoreboard of the bikes."},
                    {"t": 102.2, "caption": "Random columns fool the deep questions."}],
        "body": [
            """<p><b>The scoreboard.</b> The tree is wrong by 54 bikes. The simple average has 58. The difference is small: the range is from 0 to 9. The line with the same plain table has 155.</p>""",
            """<p><b>But not the best.</b> With the columns that we made by hand in episode 3, the line has 48. The tree did a large part of this work alone, but not all of it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Useless columns.</b> With 100 random columns, the first questions stay good. Deep in the tree, the groups are small, and with 100 tries, some random column looks useful by accident. 355 of 797
questions are about noise, and the error goes from 54 to 57.</p>""",
            """<p><b>Growth.</b> A tree answers with averages of the past. It can't say more than 800 here, but the busiest test hour had 977 bikes. A line can continue a trend, a tree can't.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A tree needs little preparation. It is weak in small groups, and it can't go beyond what it has seen.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Why do random columns appear mostly deep in the tree?",
             "options": ["The method asks about new columns last", "Small groups make accidents look useful", "Random numbers are smaller than real ones"],
             "answer": "B.", "why": "With many hours, an accident averages out. With ten hours, one of 100 random columns can seem to split them well.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“A shop grows every year. A tree that learned from the last three years can guess a sales number that is higher than all it has seen.”",
             "answer": "False.", "why": "Its answers are averages of known numbers, so they are never higher than the highest one.", "key": {"value": False}},
        ],
    },
]
