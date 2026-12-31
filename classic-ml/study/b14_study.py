"""Study guide content for Classic Machine Learning, episode 14: The Whole Scoreboard.

Build:  python framework/study_guide.py classic-ml b14
Our numbers: code/b14_scoreboard (31 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 14",
    "title": "The Whole Scoreboard",
    "tagline": "Eight closed weeks, opened once",
    "duration": "2:37",
    "intro": """<p>Since episode 1, eight weeks of the bike table were closed. No method was built or chosen with them. In the finale, we open them once, for all methods. The result isn't what we expected, and the most
interesting part is the question why.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 (simple guess), 3 (better columns), 9 (forest), 10 (boosting) and 13 (network and language model). Code: <code>code/b14_scoreboard</code>. Data: Bike
Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "A test that is opened once",
        "segment": (7.5, 62.2),
        "figures": [{"t": 40.9, "caption": "What we knew, and our bet."},
                    {"t": 61.3, "caption": "What happened on the closed weeks."}],
        "body": [
            """<p><b>Why keep weeks closed?</b> In every episode we looked at the old test weeks again. Each look is a small chance to pick something that fits them only by luck. So for the final result, we need weeks that
nobody has looked at.</p>""",
            """<p><b>First the plan, then the data.</b> We wrote down all methods and all settings, put the plan online, and only then opened the weeks. In science this is called preregistration. Nobody can say afterwards that we
changed the rules, not even we ourselves.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> We expected the pair of forest and network to win. But forest (58), pair (58) and boosting (57) are level, and all are worse than before. The bigger language model wins with 35. Its range over
days is 30 to 41, that of boosting 47 to 68.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Write down the rules before you look. Then a surprise is a real surprise.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You try 50 settings and look at the closed test each time. You report the best result. What is wrong?",
             "options": ["Nothing, the test was closed", "The best of 50 is partly luck, so the result looks too good", "50 settings are too few"],
             "answer": "B.", "why": "With every look, the test becomes a part of the search. It isn't closed any more.", "key": {"choice": 1}},
            {"kind": "number", "q": "The forest was wrong by 41 on the old weeks and by 58 on the closed weeks. How many bikes an hour is it worse?",
             "answer": "17.", "why": "58 − 41 = 17.", "key": {"parts": [{"label": None, "value": 17, "tol": 0, "unit": "bikes"}]}},
        ],
    },
    {
        "title": "What the table doesn't say",
        "segment": (62.2, 112.0),
        "figures": [{"t": 71.7, "caption": "Three weeks make most of the difference."},
                    {"t": 98.1, "caption": "Without the date, most of the lead is gone."}],
        "body": [
            """<p><b>Look where the errors are.</b> In five of the eight weeks, forest and language model are at most 7 bikes apart. In the week of Thanksgiving and in the two weeks around Christmas, the forest is wrong by 82 to
120.</p>""",
            """<p><b>The reason.</b> For our methods, Thanksgiving is only a day with workday = 0. The language model also gets no word about holidays. But if we hide the month and the day number, its error on the holidays goes from
44 to 112. So it uses the date, and it seems to know what happens on these days.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Be careful.</b> This table is public. With all known bikes times 1.7, the error stays at 36, so the model doesn't just repeat numbers. But we can't be sure that it has never seen the table. A better test would
use a table that was never online.</p>""",
            """<div class="box key"><b class="t">Key idea</b>One average error hides a lot. Look at weeks and groups, and ask what the method knows and what it can't know.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Without month and day number, the language model gets much worse on holidays. What does this show?",
             "options": ["It needs the date for these days", "It has never seen the table", "It can't calculate"],
             "answer": "A.", "why": "We took away only the date. So the date must have helped. Where its knowledge comes from, the test doesn't say.", "key": {"choice": 0}},
            {"kind": "tf", "q": "“The language model won, so it is better than a forest on every table.”",
             "answer": "False.", "why": "This was one table with public data, and most of the lead came from a few holidays. In a table with numbers from a machine, for example, there is no Christmas to know about.", "key": {"value": False}},
        ],
    },
    {
        "title": "Which one would you use?",
        "segment": (112.0, 154.4),
        "figures": [{"t": 126.1, "caption": "One more column helps the network, not the forest."},
                    {"t": 140.7, "caption": "Error isn't everything: time, size and price."}],
        "body": [
            """<p><b>Give the knowledge to the table.</b> We add one column: is it a holiday time? The network improves from 62 to 51, the forest only from 58 to 57. The known hours have just one Christmas, so there is little to
learn from. We tried this after opening the weeks, so it's an idea for the next test, not a result of this one.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A good order.</b> First the simple guess. Then a line with good columns: small, fast, and you can read every weight. Then boosting or a forest. A language model is worth a try if there are few rows, or if
knowledge from outside the table matters. It costs money for every answer, and you can't look inside.</p>""",
            """<p><b>What we didn't test.</b> Other cities, other years, a weather forecast instead of the real weather. Our order holds for this table, and for these eight weeks.</p>""",
            """<div class="box key"><b class="t">Key idea</b>There's no best method for all tables. There's a good way to compare them: a simple guess first, later weeks as a test, and one test closed until the end.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The language model costs 4 US cents for each day of guesses. How many dollars are that for 365 days?",
             "answer": "14.60 dollars.", "why": "365 × 4 = 1,460 cents = 14.60 dollars.", "key": {"parts": [{"label": None, "value": 14.6, "tol": 0.01, "unit": "dollars"}]}},
            {"kind": "mc", "q": "You must explain to a customer why the guess for tomorrow is so high. Which method makes this easiest?",
             "options": ["The forest with 200 trees", "The line with good columns", "The language model"],
             "answer": "B.", "why": "The guess of a line is a sum: you can show how much each column adds.", "key": {"choice": 1}},
        ],
    },
]
