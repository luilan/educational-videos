"""Study guide content for Find It: Search and Recommendations, episode 2: Which Words Count?

Build:  python framework/study_guide.py search q02
Our numbers: code/q02_words (1 Jan 2027). Texts and questions: Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 2",
    "title": "Which Words Count?",
    "tagline": "Putting the best page first",
    "duration": "2:21",
    "intro": """<p>An index finds all pages with our words. But which page should be first? We try five ways to give points, on questions where people have judged the answers.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the index). The logarithm turns big differences into small ones: log 10 is 2.3, and log 100 is 4.6 (natural logarithm). Code: <code>code/q02_words</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Counting is not enough",
        "segment": (7.5, 66.5),
        "figures": [{"t": 45.9, "caption": "The winner when every time counts. It's the wrong topic."},
                    {"t": 59.6, "caption": "Where its points come from."}],
        "body": [
            """<p><b>The test.</b> In the 1960s, a team in Cranfield (England) collected 1,400 short texts about flight and 225 questions. People judged which texts help with each question: about 8 on average. We use 113 of the questions. The others stay locked
until the last episode, so that we can't fit our search to them.</p>""",
            """<p><b>Idea 1: count.</b> Every time a word of the question is in the text, the text gets a point. For a question about heat in composite slabs, a text about shock waves wins. It has “of” 36 times and “in” 17 times, and “heat” not once. On
average, only 0.2 of the first ten texts are good. (By chance, it would be 0.06.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Idea 2: every word once.</b> Now “of” can give one point at most. That gives 1.7 good texts in the first ten.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If you just count, the small words decide, and long texts win.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The question is “heat in slabs”. A text has “heat” 2 times, “in” 9 times and “slabs” once. How many points does it get if every time counts?",
             "answer": "12.", "why": "2 + 9 + 1 = 12, and 9 of these points come from “in”.", "key": {"parts": [{"label": None, "value": 12, "tol": 0, "unit": "points"}]}},
            {"kind": "number", "q": "The same text, but every word counts once. How many points now?",
             "answer": "3.", "why": "All three words are there: 1 + 1 + 1.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "points"}]}},
        ],
    },
    {
        "title": "Rare words say more",
        "segment": (66.5, 88.1),
        "figures": [{"t": 80.3, "caption": "The fewer texts have a word, the higher its weight."},
                    {"t": 87.2, "caption": "Now the first text fits."}],
        "body": [
            """<p><b>Idea 3.</b> The weight of a word is log(all texts / texts with this word). “Of” is in 1,394 of 1,400 texts: weight 0.0. “Heat” is in 253: weight 1.7. “Slabs” is in only 6: weight 5.5. This weight is called IDF (inverse document frequency).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result:</b> 2.4 good texts in the first ten. It was better for 53 questions, worse for 5, and the same for the others.</p>""",
            """<p><b>Rare isn't always important.</b> In these texts, “what” is a rare word (16 texts), because reports don't ask questions. So “what” gets a high weight, 4.5, although it says nothing about heat. The rule only counts. It doesn't understand.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A word that is everywhere can't tell texts apart. A rare word can.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A cookbook website has 1,000 recipes. “Salt” is in 900, “saffron” in 12. Which word tells more about a recipe?",
             "options": ["Salt, because it's in more recipes", "Saffron, because it's rarer", "Both the same"],
             "answer": "B.", "why": "“Saffron” leaves 12 recipes, “salt” still leaves 900.", "key": {"choice": 1}},
            {"kind": "number", "q": "A word is in every text of a library. What is its weight, log(all texts / texts with this word)?",
             "answer": "0.", "why": "All texts divided by all texts is 1, and log 1 = 0.", "key": {"parts": [{"label": None, "value": 0, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "The second time adds less",
        "segment": (88.1, 132.2),
        "figures": [{"t": 100.3, "caption": "How often times how rare: worse than rare alone."},
                    {"t": 113.9, "caption": "The repair: a curve that gets flatter."}],
        "body": [
            """<p><b>Idea 4: how often × how rare</b> sounds like the best of both. But it gives only 2.1. A text with “slabs” ten times gets ten times the points, and can win with this one word alone.</p>""",
            """<p><b>Idea 5: a flatter curve.</b> Instead of the number of times, we use 1 + log(times). Once gives 1, twice gives 1.7, ten times gives 3.3. That's 2.5 good texts in the first ten, the best number so far.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Is 2.5 better than 2.4?</b> We don't know. Against “rare words, once”, 28 questions got better and 17 got worse. If we draw the questions again and again, the difference goes from −0.04 to +0.33, so it may be zero. Against “how often × how rare”, idea
5 is clearly better (43 better, 5 worse).</p>""",
            """<p><b>The limits.</b> Two or three good texts of ten isn't much, when there are about 8. And these are old texts about one topic. In other libraries, the numbers will be different.</p>""",
            """<div class="box key"><b class="t">Key idea</b>More of the same word is a better sign, but less and less so.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A word is in a text 100 times. How many points does 1 + log(times) give, before the weight? (log 100 = 4.6)",
             "answer": "5.6.", "why": "1 + 4.6 = 5.6, and not 100.", "key": {"parts": [{"label": None, "value": 5.6, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“Method A has 2.5 and method B has 2.4 on 113 questions. So A is better.”",
             "answer": "False.", "why": "Maybe. But with other questions, B could be ahead. Look at the range of the difference.", "key": {"value": False}},
        ],
    },
]
