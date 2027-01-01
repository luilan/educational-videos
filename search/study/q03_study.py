"""Study guide content for Find It: Search and Recommendations, episode 3: Long Texts Cheat.

Build:  python framework/study_guide.py search q03
Our numbers: code/q03_length (1 Jan 2027). Texts and questions: Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 3",
    "title": "Long Texts Cheat",
    "tagline": "How much should the length count?",
    "duration": "2:16",
    "intro": """<p>A long text has more words, so it collects more points, even if it isn't about your question. We stop that, without punishing long texts too much. The result is BM25, a formula that many search engines still use.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (rare words get a higher weight, and repeating a word adds less and less). Same test: 1,400 texts, 113 questions with judged answers. Code: <code>code/q03_length</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "More words, more points",
        "segment": (7.5, 40.7),
        "figures": [{"t": 28.6, "caption": "100 giants among 1,500 texts take nearly all places."},
                    {"t": 39.8, "caption": "Without giants, the first ten are still too long."}],
        "body": [
            """<p><b>Our trick.</b> We glue ten texts together, drawn by chance. This giant has about 1,560 words and isn't about anything. We put 100 giants into the library. Now 9.6 of the first ten results are giants, and the good texts fall from 2.5 to 0.3.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>It happens without tricks, too.</b> In the normal library, a text has 161 words on average. The texts in our first ten have 266. Each extra word is one more chance to match a word of the question.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If points only add up, a long text has an advantage that has nothing to do with the question.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A web page lists 5,000 different words, without any sentences. Which search puts it high for nearly every question?",
             "options": ["One that only adds up points for matching words", "One that also looks at the length", "None"],
             "answer": "A.", "why": "The page has nearly every word, so it gets points for every question.", "key": {"choice": 0}},
            {"kind": "number", "q": "There are 1,400 texts and 100 giants. If the first ten were drawn by chance, how many of them would be giants, on average? (two decimals)",
             "answer": "0.67.", "why": "10 × 100 / 1,500 = 0.67. We got 9.6.", "key": {"parts": [{"label": None, "value": 0.67, "tol": 0.01, "unit": "giants"}]}},
        ],
    },
    {
        "title": "Too much, too little",
        "segment": (40.7, 64.6),
        "figures": [{"t": 52.4, "caption": "Dividing by the length goes too far the other way."},
                    {"t": 63.7, "caption": "Good texts are as long as all the others."}],
        "body": [
            """<p><b>Points ÷ length.</b> This removes all giants. But now very short texts win: 85 words on average in the first ten. One match in a tiny text is enough. We get 2.3 good texts, not better than 2.5. (Maybe a bit worse: 41 questions got worse, 32 better.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>What should it look like?</b> The good texts have 160 words on average, all texts 161. So in this library, the length says nothing about quality. A fair search should show texts of about average length.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Look at what your search prefers. If it's something that the good answers don't have, the search is unfair.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Text A has 20 points and 400 words, text B has 6 points and 60 words. What does B get with points ÷ length?",
             "answer": "0.1.", "why": "6 / 60 = 0.1. Text A gets 20 / 400 = 0.05, so the short text wins now.", "key": {"parts": [{"label": None, "value": 0.1, "tol": 0.001, "unit": "points for each word"}]}},
            {"kind": "tf", "q": "“Good texts are 160 words long on average. So every text with 160 words is good.”",
             "answer": "False.", "why": "All texts together have nearly the same average. The length doesn't separate good from bad.", "key": {"value": False}},
        ],
    },
    {
        "title": "BM25",
        "segment": (64.6, 126.1),
        "figures": [{"t": 87.2, "caption": "The same word, once, in texts of different lengths."},
                    {"t": 108.3, "caption": "BM25 against the two simpler ways."}],
        "body": [
            """<p><b>The formula,</b> from the 1990s (Robertson and others): points = weight × times × (k + 1) / (times + k × size), with size = 1 − b + b × length / average length. We take k = 1.5 and b = 0.75, two usual values.</p>""",
            """<p><b>What it does.</b> A word that is there once gives 1.3 points in a text of half the average length, 1.0 in an average text, 0.4 in one that is four times as long, and 0.2 in a giant. And however often a word is repeated, it never gives more than k + 1 = 2.5.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result:</b> 3.0 good texts in the first ten. 44 questions got better, 9 worse, and the difference is clear (+0.27 to +0.63). The first ten have 167 words on average, and only 0.9 giants are left.</p>""",
            """<p><b>The dial b</b> says how strongly the length counts. Between 0.5 and 1, the result stays between 2.98 and 3.05. When we chose k and b on four fifths of the questions and tested on the rest, we got 3.05. In a library with very different texts, other values can
be better.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Compare a text with the average: a long one needs more matches for the same points, but not in full proportion.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "k = 1.5, b = 0.75, and the text has exactly the average length, so size = 1. A word is there 3 times. How many points is that, before the weight? (two decimals)",
             "answer": "1.67.", "why": "3 × 2.5 / (3 + 1.5) = 7.5 / 4.5 = 1.67. Three times the word isn't three times the points.", "key": {"parts": [{"label": None, "value": 1.67, "tol": 0.01, "unit": "points"}]}},
            {"kind": "mc", "q": "What happens with b = 0?",
             "options": ["Long texts get no points", "The length doesn't count at all", "Every text has the same points"],
             "answer": "B.", "why": "Then size = 1 for every text, and the giants come back.", "key": {"choice": 1}},
        ],
    },
]
