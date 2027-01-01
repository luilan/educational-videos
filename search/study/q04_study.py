"""Study guide content for Find It: Search and Recommendations, episode 4: Is It Any Good?

Build:  python framework/study_guide.py search q04
Our numbers: code/q04_measure (1 Jan 2027). Texts and questions: Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 4",
    "title": "Is It Any Good?",
    "tagline": "How to measure a search",
    "duration": "2:20",
    "intro": """<p>We changed our search three times, and each time we counted the good texts in the first ten. But is that the right measure? And how sure can we be after 113 questions?</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 3 (three searches: one ignores the length of a text, one divides the points by it, and BM25 is in between). Code: <code>code/q04_measure</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "The place counts",
        "segment": (7.5, 56.1),
        "figures": [{"t": 42.1, "caption": "The same three good texts, but not the same score."},
                    {"t": 55.2, "caption": "Most questions don't even have ten good texts."}],
        "body": [
            """<p><b>Points for the place.</b> People look at the top first. So a good text on place p counts 1 / log2(p + 1): place 1 gives 1, place 2 gives 0.63, place 10 gives 0.29. Add them up, and divide by the best possible list. This measure is called nDCG.</p>""",
            """<p><b>Example with 8 good texts:</b> three of them on places 1, 2 and 3 give 0.54. The same three on places 8, 9 and 10 give 0.23.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Know the best possible number.</b> 74 of our 113 questions have fewer than ten good texts. So even a perfect search gets only 7.1 good texts in the first ten, on average. Our 3.0 isn't 30% of what's possible, but 42%.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A number means little until you know what the best possible number is.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A question has 4 good texts. A search shows all 4 in the first ten, and 6 others. What share of the first ten is good, in percent?",
             "answer": "40%.", "why": "4 of 10. And it can't be better for this question: the search found everything.", "key": {"parts": [{"label": None, "value": 40, "tol": 0, "unit": "%"}]}},
            {"kind": "number", "q": "A good text is on place 3. How many points is that, with 1 / log2(place + 1)?",
             "answer": "0.5.", "why": "log2(4) = 2, and 1 / 2 = 0.5.", "key": {"parts": [{"label": None, "value": 0.5, "tol": 0.001, "unit": "points"}]}},
        ],
    },
    {
        "title": "Different measure, different winner",
        "segment": (56.1, 90.3),
        "figures": [{"t": 79.5, "caption": "Two searches, two measures, two winners."},
                    {"t": 89.4, "caption": "BM25 is ahead in all five."}],
        "body": [
            """<p><b>Two weaker searches.</b> The one that ignores the length has more good texts in the first ten (2.5 against 2.3). But the one that divides by the length has a good first text more often (63 against 59 of 113 questions). So each of them wins once.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Both differences are small.</b> If we draw the questions again and again, both can be zero. So the honest answer is: we don't know which one is better.</p>""",
            """<p><b>BM25</b> is ahead of both in all five measures, and each time the whole range of the difference is above zero. For a clear winner, the choice of the measure hardly matters. For a close race, it can decide everything.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If the winner changes with the measure, be careful with the word “better”.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A lawyer must find every old contract about one house. Which measure fits?",
             "options": ["Is the first result good?", "Which share of all good texts was found?", "How quickly does the page load?"],
             "answer": "B.", "why": "Missing one contract can be bad. So it's about finding all of them.", "key": {"choice": 1}},
            {"kind": "mc", "q": "You ask your phone: how old is the Eiffel Tower? Which measure fits?",
             "options": ["Is the first result good?", "Which share of all good texts was found?", "How many results are there?"],
             "answer": "A.", "why": "One good answer is enough, and it should come first.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "How many questions?",
        "segment": (90.3, 130.0),
        "figures": [{"t": 112.7, "caption": "More questions, fewer wrong conclusions."},
                    {"t": 123.3, "caption": "The order of the steps."}],
        "body": [
            """<p><b>Just try one?</b> We compare BM25 with the search that ignores the length, and draw small groups of questions, 20,000 times. With one question, BM25 looks better in 39% of the tries, and 53% are a draw. With five questions, it looks better in 80%, and the other
one in 8%. With 20, BM25 looks better in 98%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>That was a big difference.</b> For the two weaker searches, the picture after 20 questions is still mixed: one looks better in 74% of the tries, the other one in 21%.</p>""",
            """<p><b>The limits.</b> We draw from our own 113 questions, so this shows how our test behaves, and not every test. And people judged the texts long ago. A good text that nobody judged counts as bad.</p>""",
            """<div class="box key"><b class="t">Key idea</b>First the need, then the measure, then the comparison. If you choose the measure at the end, you choose the winner.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“I tried three searches in the new version, and two were better. So we should switch.”",
             "answer": "False.", "why": "Three tries are too few. Even the clearly better search doesn't always look better with so few questions.", "key": {"value": False}},
            {"kind": "mc", "q": "A team tests a new search with eight measures. One of them is better, seven are not. They report only this one. What's wrong?",
             "options": ["Nothing, it's true", "They chose the measure after seeing the results", "Eight measures are too few"],
             "answer": "B.", "why": "With eight tries, one often looks good by chance alone.", "key": {"choice": 1}},
        ],
    },
]
