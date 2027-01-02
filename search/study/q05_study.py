"""Study guide content for Find It: Search and Recommendations, episode 5: One Word, Many Forms

Build:  python framework/study_guide.py search q05
Our numbers: code/q05_endings (2 Jan 2027). Texts: 20 novels from Project Gutenberg, and the Cranfield test collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 5",
    "title": "One Word, Many Forms",
    "tagline": "Cutting off the endings, and what it costs",
    "duration": "2:10",
    "intro": """<p>For our search, “whale” and “whales” are two different words. If we cut off the endings, they become one. That sounds like a clear win. But is it?</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (rare words count more) and episode 4 (good texts in the first ten). Code: <code>code/q05_endings</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Cut off the endings",
        "segment": (7.5, 46.0),
        "figures": [{"t": 28.5, "caption": "Three forms, one short piece."},
                    {"t": 45.1, "caption": "The same search, before and after."}],
        "body": [
            """<p><b>The idea.</b> Cut the ending of each word, and keep only the front part. Whale, whales and whaling all become “whal”. This is called stemming. The piece doesn't have to be a real word. It only has to be the same for all forms.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Our rules,</b> one after the other: cut -s, then -ing, -ed or -ly, then an -e at the end. Short words stay as they are, because too little would be left. Our program has some more details, for example bodies → body and stopped → stop.</p>""",
            """<p><b>What changes:</b> in our 20 novels, “whales” is on 182 pages. With all its forms, it's 577 pages. The index gets smaller, too: in the texts about flight, 7,467 different words become 5,398.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Use the same rules for the texts and for the question. If you cut only one of them, they don't fit anymore.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Cut -s, then -ing, -ed or -ly, then -e. What's left of “plates”?",
             "options": ["plate", "plat", "pla"],
             "answer": "B.", "why": "First the s goes: plate. Then the e goes: plat.", "key": {"choice": 1}},
            {"kind": "mc", "q": "A library cuts the endings in its texts, but forgets to do it with the questions. Somebody searches for “heating”. What happens?",
             "options": ["Everything works", "“heating” isn't found, because the index only has “heat”", "It finds too many texts"],
             "answer": "B.", "why": "“heating” isn't in the index anymore. Both sides need the same rules.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "False friends and missed friends",
        "segment": (46.0, 63.8),
        "figures": [{"t": 56.5, "caption": "Two different words become one."},
                    {"t": 62.9, "caption": "These forms stay apart."}],
        "body": [
            """<p><b>False friends.</b> The rules only see letters. Evening becomes even, and news becomes new. “Evening” is on 766 pages of our novels, but “even” is on 2,043. So a search for evening is full of pages about something else.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Missed friends.</b> Knife and knives, mouse and mice, run and ran: here the middle of the word changes, and cutting the end doesn't help.</p>""",
            """<p><b>What can you do?</b> You can keep a list of exceptions, or a dictionary with all forms of each word. It costs more work, and every language needs its own.</p>""",
            """<div class="box key"><b class="t">Key idea</b>There are two kinds of mistakes: joining words that don't belong together, and missing forms that do. If you cut more, you get more of the first kind and fewer of the second.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which pair is a false friend with our rules?",
             "options": ["“heated” and “heats”", "“winged” and “wings”", "“evenly” and “evening”"],
             "answer": "C.", "why": "Both become “even”, but an evening has nothing to do with evenly.", "key": {"choice": 2}},
            {"kind": "tf", "q": "With our rules, a search for “teeth” also finds “tooth”.",
             "answer": "False.", "why": "The middle of the word changes, not the end.", "key": {"value": False}},
        ],
    },
    {
        "title": "Does it help?",
        "segment": (63.8, 117.4),
        "figures": [{"t": 77.4, "caption": "Whole sentences: a small gain that could be luck."},
                    {"t": 92.5, "caption": "Only the rarest word: a small but clear gain."}],
        "body": [
            """<p><b>Whole questions.</b> Good texts in the first ten: 3.0 before, 3.1 after. 27 questions get better, 16 get worse, and the range of the difference is from −0.03 to +0.21. So it could be zero. Cutting only the -s does just as well (3.1, and its range starts just above zero, at +0.01).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Only one word.</b> Our questions have about 16 different words each. If one form doesn't fit, other words may. With only the rarest word of each question, the endings help: 0.9 → 1.1 (+0.08 to +0.33). 13 questions get better, 2 get worse. With the two rarest words, there's also a small gain. With three or five, it's not clear.</p>""",
            """<p><b>Why some questions lose.</b> “Flows” is in 136 texts, “flow” is in 701. Rare words count more. Joined with “flow”, the word becomes common and loses weight.</p>""",
            """<p><b>The simple trick.</b> Keep only the first six letters: 3.1, as good as our rules. But we tried nine lengths and show you the best one, so be careful. With three letters, it's 2.5.</p>""",
            """<div class="box key"><b class="t">Key idea</b>More pages found isn't the same as better results. Test it with the kind of questions that your users really ask.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Where would you expect endings to matter most?",
             "options": ["A shop where people type one word, like “lamps”", "A search where people paste whole paragraphs", "It's the same everywhere"],
             "answer": "A.", "why": "With one word, nothing else can help if the form doesn't fit. In our test, the gain was clear only for very short questions.", "key": {"choice": 0}},
            {"kind": "number", "q": "27 questions get better and 16 get worse, of 113. How many stay the same?",
             "answer": "70.", "why": "113 − 27 − 16 = 70. For most questions, the endings change nothing in the count.", "key": {"parts": [{"label": None, "value": 70, "tol": 0, "unit": "questions"}]}},
        ],
    },
]
