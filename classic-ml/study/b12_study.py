"""Study guide content for Classic Machine Learning, episode 12: Which Column Matters?

Build:  python framework/study_guide.py classic-ml b12
Our numbers: code/b12_which_column (31 Dec 2026). Data: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 12",
    "title": "Which Column Matters?",
    "tagline": "Shuffle it, and look",
    "duration": "2:06",
    "intro": """<p>Nobody can read a forest with 200 deep trees. But we can ask it questions. If we destroy one column by shuffling it, and the guesses get much worse, the forest needs this column. This trick works with
every method. It also has traps, and one of them says “zero” about a column that we can't do without.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 9 (random forest). Code: <code>code/b12_which_column</code>. Data: Bike
Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "Shuffle one column",
        "segment": (7.5, 45.6),
        "figures": [{"t": 28.9, "caption": "Only the hours are mixed. The rest stays."},
                    {"t": 44.9, "caption": "How much worse is the forest?"}],
        "body": [
            """<p><b>The trick.</b> Take the test table, and mix the values of one column. Each hour now has the clock time of another hour. The column still contains the same numbers, but they no longer belong to
their rows. Then the same forest guesses again.</p>""",
            """<p><b>The result.</b> With the right table, the forest is wrong by 41 bikes. A shuffled hour adds 192, a shuffled workday 56, temperature and humidity 14 each. The wind adds nothing.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why it is popular.</b> You don't have to train anything again, and you don't have to look inside. It works for a line, a forest or a neural network. Its name is permutation importance.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Importance = error with the shuffled column − error with the right column.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A method is wrong by 30. After shuffling the age, it is wrong by 42. What is the importance of the age?",
             "answer": "12.", "why": "42 − 30 = 12.", "key": {"parts": [{"label": None, "value": 12, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "What changes when we shuffle a column of the test table?",
             "options": ["The trees of the forest", "Which row has which value in this column", "The true number of bikes"],
             "answer": "B.", "why": "The forest and the truth stay the same. Only the values of this column move to other rows.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Zero, and still needed",
        "segment": (45.6, 80.5),
        "figures": [{"t": 56.5, "caption": "Shuffled: 0. Taken out: 97 instead of 41."},
                    {"t": 70.4, "caption": "All test days are on the same side of every question."}],
        "body": [
            """<p><b>The surprise.</b> Shuffling the day number changes nothing at all. But if we take it out and grow a new forest, the error goes from 41 to 97.</p>""",
            """<p><b>The reason.</b> The trees learned from day 0 to 618, and the test has the days 619 to 674. All limits in the questions are below 619, so for the trees, all test days are equally late. If they
swap places, no answer changes. But the column tells the forest that it is late, and so that the rental is large.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Shuffle or remove?</b> Shuffling asks: does this forest need the differences between these rows? Removing asks: can another forest do the job without this column? For the hour, removing costs less (123) than
shuffling (192), because the new forest can use other columns a little more, and it isn't misled by a wrong hour.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An importance of zero doesn't mean that a column is useless. Before you delete it, train again without it.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "All rows of the test table have the country “Spain”. What is the shuffle importance of the country?",
             "options": ["0", "Large, if the method uses it often", "Below 0"],
             "answer": "A.", "why": "Mixing equal values changes nothing. In training, with many countries, the column may still be very important.", "key": {"choice": 0}},
            {"kind": "tf", "q": "“The shuffle importance is 0, so we can delete the column without a new test.”",
             "answer": "False.", "why": "The day number had 0, and without it the error was more than twice as large.", "key": {"value": False}},
        ],
    },
    {
        "title": "Copies and causes",
        "segment": (80.5, 115.8),
        "figures": [{"t": 102.0, "caption": "A copy makes both look less important."},
                    {"t": 109.4, "caption": "Useful for a guess, but not the reason."}],
        "body": [
            """<p><b>Copies.</b> We add a second column with the same hour. Some trees ask the first, some the second. If we shuffle one, the other still helps. So both get about half: 91 and 101 instead of 192.</p>""",
            """<p><b>In real tables,</b> exact copies are rare, but many columns say almost the same: temperature and season, or price and size. Each of them can look unimportant, although together they matter. Shuffle such
columns together, in the same order. For the two temperatures, this gives 17, close to the 14 without a copy.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Not the cause.</b> The hour helps to guess, because people ride to work in the morning. If you change the clock, nobody rents more bikes. Importance tells you what a method uses. It doesn't tell you what would
happen if you changed something in the world.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Columns that say the same hide each other. And important for a guess is not the same as a cause.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A table has the size of a flat in square metres, and again in square feet. Both have a small importance. What do you do?",
             "options": ["Delete both", "Shuffle both together", "Say that the size doesn't matter"],
             "answer": "B.", "why": "They are copies. Each one covers for the other.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“The number of umbrellas on the street is important for guessing rain. So if we hand out umbrellas, it will rain.”",
             "answer": "False.", "why": "Umbrellas help to guess the rain, but they don't cause it.", "key": {"value": False}},
        ],
    },
]
