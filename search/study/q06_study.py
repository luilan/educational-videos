"""Study guide content for Find It: Search and Recommendations, episode 6: Did You Mean…?

Build:  python framework/study_guide.py search q06
Our numbers: code/q06_typos (2 Jan 2027). Texts: 20 novels from Project Gutenberg. The typing mistakes are made up.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 6",
    "title": "Did You Mean…?",
    "tagline": "Typing mistakes, and who shouldn't be corrected",
    "duration": "2:13",
    "intro": """<p>A search that repairs typing mistakes is very useful. But the same program also “repairs” words that were right, above all names. We build one and count both.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 (the index knows all words of the library). Code: <code>code/q06_typos</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "One mistake away",
        "segment": (14.5, 49.6),
        "figures": [{"t": 27.1, "caption": "Four kinds of mistakes."},
                    {"t": 35.7, "caption": "Three of them are words in our novels."}],
        "body": [
            """<p><b>Try everything.</b> If a word isn't in the dictionary, we make all strings that are one mistake away: one letter too many, one missing, one wrong, or two neighbours swapped. For “whael”, that's 285 strings. Only three of them are words in our novels.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Take the most common one.</b> “Whale” comes 1,277 times, “wheel” 72 times, “wheal” once. So we guess whale.</p>""",
            """<p><b>The test.</b> We took 10,000 words from the novels and put one mistake into each. So we know the right answer. Choosing a near word by chance repairs 62%. Choosing the most common one repairs 84%.</p>""",
            """<div class="box key"><b class="t">Key idea</b>First find the words that are near. Then ask which of them people use most.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Somebody types “hosue”. Which mistake is it, if they wanted “house”?",
             "options": ["One letter is missing", "Two neighbours are swapped", "One letter is wrong"],
             "answer": "B.", "why": "The u and the s changed places.", "key": {"choice": 1}},
            {"kind": "number", "q": "How many different strings do you get if you leave out exactly one letter of “cat”?",
             "answer": "3.", "why": "at, ct, ca.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "strings"}]}},
        ],
    },
    {
        "title": "Mistakes that stay",
        "segment": (49.6, 66.6),
        "figures": [{"t": 56.5, "caption": "The common word wins, and it's wrong."},
                    {"t": 65.7, "caption": "A mistake that nobody sees."}],
        "body": [
            """<p><b>The wrong word.</b> “Whae” could be whale or what. “What” is used more often, so the program takes it. In 9% of our mistakes, it takes a wrong word like this.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Hidden mistakes.</b> In 3.5% of the cases, the mistake makes another real word, like form instead of from. The program looks at one word at a time, so it can't notice.</p>""",
            """<p><b>What helps?</b> The words around it. “A letter form home” looks strange, and “the whae swims” is probably not about what. Real search engines also learn from people who type a word, see nothing useful, and type it again.</p>""",
            """<div class="box key"><b class="t">Key idea</b>One word alone often doesn't say what was meant. The neighbours say more.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which mistake can't be found by a program that only looks at single words?",
             "options": ["“thier” for “their”", "“there” for “three”", "“becuase” for “because”"],
             "answer": "B.", "why": "“There” is a real word. The two others aren't in the dictionary.", "key": {"choice": 1}},
            {"kind": "tf", "q": "The most common near word is always the right one.",
             "answer": "False.", "why": "“Whae” becomes “what”, even if the person wanted “whale”.", "key": {"value": False}},
        ],
    },
    {
        "title": "Words that were right",
        "segment": (66.6, 115.2),
        "figures": [{"t": 78.9, "caption": "Right, but unknown."},
                    {"t": 103.7, "caption": "If one word in ten has a mistake."}],
        "body": [
            """<p><b>New words.</b> We take one novel away, build the dictionary from the other 19, and do this for each novel. We look at the 15 most common words that only this novel has, mostly names. Of these 300 words, 109 get changed: Holmes → holes, Darcy → Darby, Jaggers → daggers.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Count both sides.</b> Of all right words in running text, only 1.5% get changed. That sounds like nothing. But there are many more right words than wrong ones. If one word in ten has a mistake (our assumption), then of 100 changed words, 79 are repaired, 9 get the wrong word, and 12 were fine before.</p>""",
            """<p><b>Being careful has a price.</b> If we only change a word when the new one comes at least 100 times, almost no right words are hurt (0.3%). But then only 64% of the mistakes get repaired, not 84%.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Ask “did you mean…?” and don't just replace. And use the words of your own library, so its names are known.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "1,000 words are typed, and 20 of them have a mistake. The program repairs all 20, but it also changes 2% of the 980 right words. About how many right words does it change?",
             "answer": "About 20.", "why": "2% of 980 is 19.6. So about half of all changes are wrong, even though the program looks almost perfect.", "key": {"parts": [{"label": None, "value": 20, "tol": 1, "unit": "words"}]}},
            {"kind": "mc", "q": "A shop sells a brand called “Nuk”. Customers who search for it get results for “nut”. What's the best first step?",
             "options": ["Switch off all corrections", "Add the names of the shop's own products to the dictionary", "Tell the customers to type better"],
             "answer": "B.", "why": "A known word isn't changed. The corrections can stay for everything else.", "key": {"choice": 1}},
        ],
    },
]
