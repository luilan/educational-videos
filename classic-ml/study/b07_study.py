"""Study guide content for Classic Machine Learning, episode 7: Ask Your Neighbours.

Build:  python framework/study_guide.py classic-ml b07
Our numbers: code/b07_neighbours (30 Dec 2026). Data: UCI 186, CC BY 4.0.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 7",
    "title": "Ask Your Neighbours",
    "tagline": "Guessing without any weights",
    "duration": "2:08",
    "intro": """<p>k nearest neighbours is one of the simplest methods in machine learning. It learns no weights: it keeps the table, and looks for the most similar rows. We use it to guess the
grades of wines, and fall into two traps: columns with large numbers, and columns that are useless.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (compare with the average) and episode 2 (the straight line). Code: <code>code/b07_neighbours</code>. Data: Wine Quality
(P. Cortez, A. Cerdeira, F. Almeida, T. Matos, J. Reis), UCI Machine Learning Repository, CC BY 4.0.</div>""",
}

CONCEPTS = [
    {
        "title": "The average of the neighbours",
        "segment": (7.5, 34.4),
        "figures": [{"t": 17.4, "caption": "Most wines have the grade 5 or 6."},
                    {"t": 33.4, "caption": "One new wine and its five neighbours."}],
        "body": [
            """<p><b>No training.</b> The method keeps all the wines that it knows. For a new wine, it measures the distance to each of them, takes the k nearest, and averages their
grades.</p>""",
            """<p><b>An example.</b> The five nearest wines have the grades 6, 6, 5, 5, 5. The average is 5.4. The tasters said 5, so the guess is wrong by 0.4.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The price.</b> Training costs nothing, but each guess has to look at all the known wines. With millions of rows, this gets slow.</p>""",
            """<p><b>The picture</b> shows only two of the 11 measurements. The method uses all 11.</p>""",
            """<div class="box key"><b class="t">Key idea</b>k nearest neighbours: similar rows probably have similar answers.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The four nearest wines have the grades 5, 6, 7 and 6. What is the guess with k = 4?",
             "answer": "6.", "why": "(5 + 6 + 7 + 6) / 4 = 6.", "key": {"parts": [{"label": None, "value": 6, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "When does k nearest neighbours do most of its work?",
             "options": ["When it trains", "When it guesses", "When we collect the data"],
             "answer": "B.", "why": "It has no training. Each guess needs the distance to all known rows.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Scale the columns",
        "segment": (34.4, 71.4),
        "figures": [{"t": 57.8, "caption": "Before and after scaling."},
                    {"t": 70.6, "caption": "Same method, same wines."}],
        "body": [
            """<p><b>The distance.</b> Take the difference in each column, square it, add everything, and take the root.</p>""",
            """<p><b>The trap.</b> Sulfur is measured in milligrams, and differs by 40 or more. Alcohol differs by 1 or 2 percent. So the two sulfur columns make up 99% of the
squared distance. The method finds wines with similar sulfur, and hardly looks at the rest.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Scaling.</b> From each column, subtract its average, and divide by its standard deviation (its usual distance from the average). Now all the columns count the same.
Take both numbers from the known wines only, not from the test.</p>""",
            """<p><b>The result.</b> The error falls from 0.63 to 0.55 grades. Always guessing the average is wrong by 0.69.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A distance depends on the units. Scale the columns before you compare rows.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A column has the average 10 and the standard deviation 2. What does the value 13 become after scaling?",
             "answer": "1.5.", "why": "(13 − 10) / 2 = 1.5.", "key": {"parts": [{"label": None, "value": 1.5, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "We measure alcohol in grams per litre instead of percent, so all its numbers are about 8 times larger. We don't scale. What happens?",
             "options": ["Nothing, it is the same wine", "Alcohol counts more in the distance", "Alcohol counts less in the distance"],
             "answer": "B.", "why": "Larger differences count more, although nothing about the wine has changed.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "How many neighbours, how many columns?",
        "segment": (71.4, 111.4),
        "figures": [{"t": 84.3, "caption": "Not too few, not too many."},
                    {"t": 110.4, "caption": "100 useless columns hurt the neighbours, not the line."}],
        "body": [
            """<p><b>Choose k.</b> With k = 1, we copy one single opinion: 0.64. With k = 1,000, everybody gets almost the same grade. We try many values on extra wines, not on the test, and
choose 15.</p>""",
            """<p><b>Useless columns.</b> Each random column adds a random piece to every distance. With 100 of them, the nearest wine is at 79% of the distance to a typical wine. Before, it was 23%.
“Near” means almost nothing now, and the error is 0.63.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The straight line</b> is as good as the neighbours here: 0.55 for both. It can give a useless column a small weight, so its error only goes to 0.56.</p>""",
            """<p><b>Look for copies.</b> 1,177 of the 6,497 rows in the original table are exact copies, and we removed them. If they stay, k = 1 finds the twin of many test wines, and its error looks like
0.47. It is a leak, as in episode 4.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Choose k on extra data. Give this method only columns that matter.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If k is as large as the number of known wines, the method always guesses the average.”",
             "answer": "True.", "why": "Then all known wines are neighbours of every new wine.", "key": {"value": True}},
            {"kind": "tf", "q": "“More columns always make k nearest neighbours better, because it knows more.”",
             "answer": "False.", "why": "Useless columns count as much as good ones in the distance.", "key": {"value": False}},
        ],
    },
]
