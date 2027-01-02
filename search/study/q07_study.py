"""Study guide content for Find It: Search and Recommendations, episode 7: Side by Side

Build:  python framework/study_guide.py search q07
Our numbers: code/q07_phrases (2 Jan 2027). Texts: 20 novels from Project Gutenberg, and the Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 7",
    "title": "Side by Side",
    "tagline": "Phrases, and what they cost",
    "duration": "2:14",
    "intro": """<p>86 pages of our novels have the words “red” and “house”. Not one of them has a red house. To find phrases, the search has to know where the words are. That's easy to build, but it isn't free.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the index: a list of pages for each word) and episode 3 (BM25). Code: <code>code/q07_phrases</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Write down the place",
        "segment": (7.5, 46.3),
        "figures": [{"t": 26.4, "caption": "Both words, but the water is white."},
                    {"t": 38.0, "caption": "Two places, one after the other."}],
        "body": [
            """<p><b>The problem.</b> Our index only knows which pages have a word. So a page about a whale and white water looks the same as a page about the white whale.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The fix.</b> For each word, we also write down its places on the page. If “white” is on place 205 and “whale” is on place 206, they stand side by side.</p>""",
            """<p><b>The result.</b> 142 pages have both words, and 84 have the phrase. In “red house” it's 86 and 0. For some words it makes no difference: all 45 pages with “new” and “york” have “New York”.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A phrase is two words with places that follow each other: the second place is the first one plus 1.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "“Old” is on the places 4, 20 and 31. “Man” is on the places 3, 19 and 32. Does the page have “old man”?",
             "options": ["No", "Yes, once", "Yes, three times"],
             "answer": "B.", "why": "Only 31 and 32 fit. At 3, 4 and 19, 20 the order is the other way round: “man old”.", "key": {"choice": 1}},
            {"kind": "number", "q": "For “captain of the guard”, “captain” is on place 50. On which place must “guard” be?",
             "answer": "53.", "why": "50 captain, 51 of, 52 the, 53 guard.", "key": {"parts": [{"label": None, "value": 53, "tol": 0, "unit": ""}]}},
        ],
    },
    {
        "title": "The price",
        "segment": (46.3, 77.7),
        "figures": [{"t": 55.3, "caption": "The places need more room than the pages."},
                    {"t": 67.4, "caption": "Too many different pairs."}],
        "body": [
            """<p><b>Memory.</b> The list of pages for all words needs 1.8 megabytes. The places need another 3.5. Together that's 2.9 times as much. A word that comes ten times on a page needs one page number, but ten places.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Store all pairs?</b> Then a phrase of two words is just one look into the index. But 41,057 different words make 721,040 different pairs, and 70% of them come only once. And phrases with three words would still be missing.</p>""",
            """<p><b>A phrase is strict.</b> “He caught once a whale in Spitzbergen that was white all over” is about a white whale, but the phrase doesn't find it. And if a phrase starts at the end of one page and goes on at the next, we miss it, too.</p>""",
            """<div class="box key"><b class="t">Key idea</b>You pay with memory, and you also lose pages that say the same in another way.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which word makes the list of places much longer than the list of pages?",
             "options": ["A rare name", "“the”", "A word that comes once on each page"],
             "answer": "B.", "why": "“The” comes many times on a page. Each time needs its own place, but the page is only listed once.", "key": {"choice": 1}},
            {"kind": "tf", "q": "If you search for the phrase “white whale”, you find every page about a white whale.",
             "answer": "False.", "why": "“A whale that was white” is the same animal in other words.", "key": {"value": False}},
        ],
    },
    {
        "title": "When does a phrase help?",
        "segment": (77.7, 117.7),
        "figures": [{"t": 103.8, "caption": "A little doesn't hurt, a lot does."},
                    {"t": 116.8, "caption": "Exact words or a loose question."}],
        "body": [
            """<p><b>The test.</b> Our 113 questions about flight are whole sentences. We add points if two neighbours in the question are also neighbours in the text. The weight of these points is chosen on one part of the questions and tested on another part.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> 2.98 good texts in the first ten without pairs, 3.03 with pairs (the difference is between −0.02 and +0.11, so it could be zero). The order of the texts gets a tiny bit better. If a pair counts twice as much as a word, it's only 2.52.</p>""",
            """<p><b>Why so little?</b> We don't know for sure. But of 397 texts with “layer”, 352 have “boundary layer”. So the pair says nearly the same as the word, and counting it again doesn't add much.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Use a phrase for names, titles and quotes. For a loose question, single words are often enough.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Where would you use a phrase?",
             "options": ["You look for a poem and remember one line exactly", "You want to know how to sleep better", "You look for ideas for a birthday party"],
             "answer": "A.", "why": "You know the exact words and their order. In the other cases, good pages can use many different words.", "key": {"choice": 0}},
            {"kind": "tf", "q": "In our test, more points for pairs always gave better results.",
             "answer": "False.", "why": "With a small weight, almost nothing changed. With a big weight, the results got worse.", "key": {"value": False}},
        ],
    },
]
