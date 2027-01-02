"""Study guide content for Find It: Search and Recommendations, episode 10: Almost the Nearest

Build:  python framework/study_guide.py search q10
Our numbers: code/q10_nearest (2 Jan 2027). Texts: 20 novels from Project Gutenberg.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 10",
    "title": "Almost the Nearest",
    "tagline": "Fast search, and what it misses",
    "duration": "2:10",
    "intro": """<p>To find the nearest vector, you can compare the question with all of them. With millions or billions, that takes too long. So real systems take a shortcut, and sometimes miss the nearest one. We measure how often.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 9 (a text as a vector of 100 numbers). Code: <code>code/q10_nearest</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Rooms in a library",
        "segment": (7.5, 58.2),
        "figures": [{"t": 38.3, "caption": "Only the nearest group is searched."},
                    {"t": 57.3, "caption": "The nearest dot is across the border."}],
        "body": [
            """<p><b>The idea.</b> We have 257,585 pieces of text, and each one is a vector. We sort them into 500 groups with similar pieces. Each group has a centre. A question is first compared with the 500 centres, and then only with the pieces of the nearest group. (The picture shows a small example with 300 dots and 6 groups.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> We look at only 0.5% of the pieces. But we find only 28% of the true ten nearest.</p>""",
            """<p><b>Why?</b> Many questions are close to a border. Then the nearest piece can be in the next group. That happens for 69% of our questions.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Groups save a lot of work. But the nearest neighbour often lives on the other side of a border.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "1,000,000 vectors are in 1,000 groups of the same size. You compare a question with all centres, and then with the pieces of 2 groups. How many comparisons is that?",
             "answer": "3,000.", "why": "1,000 centres + 2 × 1,000 pieces.", "key": {"parts": [{"label": None, "value": 3000, "tol": 0, "unit": "comparisons"}]}},
            {"kind": "mc", "q": "You look for the nearest bakery, but only in your own town. When does this go wrong?",
             "options": ["If you live in the middle of the town", "If you live at the edge of the town", "Never"],
             "answer": "B.", "why": "The nearest one may be just across the border, in the next town.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "The dial",
        "segment": (58.2, 94.7),
        "figures": [{"t": 68.9, "caption": "More rooms, fewer misses."},
                    {"t": 93.8, "caption": "What we get is nearly as near."}],
        "body": [
            """<p><b>Open more rooms.</b> With 10 groups, we find 77% of the true ten nearest. With 20, it's 88%, with 50 it's 96%. Then we look at 3%, 6% and 14% of all pieces.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Speed.</b> One question takes 6.5 milliseconds with all pieces, and 0.4 with 20 groups. That's about 16 times as fast.</p>""",
            """<p><b>Is a miss bad?</b> The true ten have an average similarity of 0.821 with the question. The ten that we find with 20 groups have 0.819. So we get other pieces, but nearly as similar ones. If you need exactly the nearest one, for example to find a copy, a miss hurts more.</p>""",
            """<div class="box key"><b class="t">Key idea</b>You can choose between speed and misses. There's no setting that's right for everybody.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A shop shows “similar products” below each product. What's a good setting?",
             "options": ["Fast, and a few misses are fine", "Perfect, even if it's very slow", "It can't use the shortcut"],
             "answer": "A.", "why": "Another similar product is nearly as good. Nobody notices the one that's missing.", "key": {"choice": 0}},
            {"kind": "tf", "q": "If you open all 500 groups, you find all of the true ten nearest.",
             "answer": "True.", "why": "Then you look at every piece. But you save nothing.", "key": {"value": True}},
        ],
    },
    {
        "title": "When the shortcut fails",
        "segment": (94.7, 115.3),
        "figures": [{"t": 105.0, "caption": "The same shortcut, other data."},
                    {"t": 114.95, "caption": "Measure first, then choose."}],
        "body": [
            """<p><b>Random vectors.</b> We did the same with vectors where every direction is equally likely. With 20 groups, we find only 28% of the true ten nearest, not 88%. Even with 100 groups, it's only 67%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> The shortcut works if similar pieces really form groups. Random vectors have no groups. We can still sort them into 500 rooms, but then the borders are everywhere.</p>""",
            """<p><b>Measure it.</b> Take a few hundred real questions, and compare them with everything once. That's slow, but you only do it once. Then you know how much the shortcut misses on your data. Other shortcuts exist, too. Many systems connect each vector with its neighbours and walk from one to the next. We didn't test that here.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A shortcut that works on one kind of data can fail on another. So measure the misses on your own.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A company says: “Our vector search finds 99% of the nearest neighbours.” What should you ask?",
             "options": ["On which data, and how fast is it then?", "What colour is the logo?", "Nothing, 99% is enough"],
             "answer": "A.", "why": "Both the data and the setting of the dial change this number.", "key": {"choice": 0}},
            {"kind": "number", "q": "For 200 questions, you know the true ten nearest. The shortcut finds 1,800 of these 2,000. What share does it find, in percent?",
             "answer": "90%.", "why": "1,800 / 2,000 = 0.9.", "key": {"parts": [{"label": None, "value": 90, "tol": 0, "unit": "%"}]}},
        ],
    },
]
