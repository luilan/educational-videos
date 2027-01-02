"""Study guide content for Find It: Search and Recommendations, episode 9: Same Meaning, Other Words

Build:  python framework/study_guide.py search q09
Our numbers: code/q09_meaning (2 Jan 2027). Texts: 20 novels from Project Gutenberg, and the Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 9",
    "title": "Same Meaning, Other Words",
    "tagline": "Words with the same neighbours",
    "duration": "2:24",
    "intro": """<p>You search for “carriage”, and the page says “coach”. A search that compares words can't see that they belong together. But their neighbours can show it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (rare words count more) and episode 3 (BM25, our best word search). Code: <code>code/q09_meaning</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Known by its neighbours",
        "segment": (7.5, 44.3),
        "figures": [{"t": 29.1, "caption": "Two words, the same neighbours."},
                    {"t": 43.4, "caption": "The nearest words (1 = same direction)."}],
        "body": [
            """<p><b>The idea.</b> Near “carriage”, our novels often have horses, road, waiting, and stopped. Near “coach”, too. Words with the same neighbours often mean something similar.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>From counts to a vector.</b> For each word, we count which words stand at most five places away, and how much more often that is than by chance. That's a very long list of numbers. We press it down to 100 numbers. This list is called the vector of the word.</p>""",
            """<p><b>Compare.</b> Two vectors that point in a similar direction belong to words with similar neighbours. Nobody told the program what a coach is. It only counted.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A word gets its numbers from the words around it. Similar neighbours, similar numbers.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "An unknown word “zibu” often stands near drink, cup, hot, and sugar. What could it be?",
             "options": ["A kind of tea", "A kind of shoe", "A town"],
             "answer": "A.", "why": "It has the neighbours of a hot drink.", "key": {"choice": 0}},
            {"kind": "tf", "q": "The program needs a dictionary with the meaning of each word.",
             "answer": "False.", "why": "It only needs many texts, and counts neighbours.", "key": {"value": False}},
        ],
    },
    {
        "title": "How good is it?",
        "segment": (44.3, 83.5),
        "figures": [{"t": 70.1, "caption": "Common words find their twin."},
                    {"t": 82.6, "caption": "Near, but not the same."}],
        "body": [
            """<p><b>A test with a known truth.</b> We take 200 words. On half of the pages, each one is replaced by an invented twin. So both mean exactly the same. Then we ask: is the twin the nearest word?</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> For words that come more than 1,000 times, it works for 49 of 50. For words that come 20 to 49 times, it works for 4 of 50. A rare word doesn't have enough neighbours to count.</p>""",
            """<p><b>The trap.</b> Nearest to “brother” are mother and father. Nearest to “laminar” (smooth flow) is its opposite, turbulent. Opposites stand in the same kind of sentences, so they have the same neighbours.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“Near” means: used in the same way. That can be the same meaning, a related word, or even the opposite.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Somebody searches for “cheap flights”. The search works only with vectors. What could go wrong?",
             "options": ["It finds nothing at all", "It also finds pages about expensive flights", "It only finds pages with the word cheap"],
             "answer": "B.", "why": "Cheap and expensive have nearly the same neighbours, so they can be near each other.", "key": {"choice": 1}},
            {"kind": "mc", "q": "For which word will this method work worst?",
             "options": ["house", "water", "a rare name of a medicine"],
             "answer": "C.", "why": "It comes only a few times, so there are too few neighbours to count.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "Search by meaning",
        "segment": (83.5, 133.7),
        "figures": [{"t": 112.0, "caption": "Each search finds texts that the other one misses."},
                    {"t": 126.7, "caption": "Not one shared word."}],
        "body": [
            """<p><b>From words to texts.</b> The vector of a text is the average of its word vectors, and rare words count more. The question gets a vector in the same way. The texts with the most similar direction come first.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Alone, it's worse.</b> 2.5 good texts in the first ten, against 3.0 with words (52 questions get worse, 19 better). An average of many words loses the details.</p>""",
            """<p><b>But it's different.</b> 67 good texts are found only by meaning, 125 only by words. One text about a missile shares no word at all with the question, and still gets place 11 of 1,400. That's a good example, chosen by us. In 73 pairs, question and good text share no word that says much. Words bring none of these texts into the first 100 places, meaning brings 13.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A search that's worse alone can still help, if it finds what the other one misses.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Words find 337 good texts, meaning finds 279, and 212 are found by both. How many different good texts do they find together?",
             "answer": "404.", "why": "337 + 279 − 212 = 404. The 212 would be counted twice.", "key": {"parts": [{"label": None, "value": 404, "tol": 0, "unit": "texts"}]}},
            {"kind": "mc", "q": "You look for the exact model number of a washing machine. Which search is better?",
             "options": ["By words", "By meaning", "Both are the same"],
             "answer": "A.", "why": "You need exactly this number. “Something similar” is the wrong machine.", "key": {"choice": 0}},
        ],
    },
]
