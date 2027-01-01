"""Study guide content for The Frontier, episode 31: Did It Notice, or Did It Know?

Build:  python framework/study_guide.py frontier x31
Paper numbers: arXiv 2612.47719 (30 Dec 2026), abstract and Table 5. Our numbers: code/x31_silent_tool (1 Jan 2027).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 31",
    "title": "Did It Notice, or Did It Know?",
    "tagline": "When a tool is wrong, and nobody says so",
    "duration": "2:50",
    "intro": """<p>An assistant gets a wrong result from a tool, and still gives the right answer. That looks careful. But maybe it only knew the answer by heart. With invented books, we can tell the difference.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> you only need to know that an assistant can use tools, for example a library catalogue. We asked Claude Haiku 5.5 and Claude Sonnet 5.6 in January 2027. Code and all runs:
<code>code/x31_silent_tool</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "A famous book and its invented twin",
        "segment": (7.5, 65.7),
        "figures": [{"t": 24.7, "caption": "The catalogue is wrong, and the assistant finds the right year."},
                    {"t": 38.0, "caption": "The same mistake, with a book that doesn't exist."}],
        "body": [
            """<p><b>A silent failure.</b> A tool gives a wrong result, but it looks like every other result. There's no error message. The assistant can only notice it if something doesn't fit.</p>""",
            """<p><b>The paper.</b> Panthi and others (arXiv 2612.47719, 30 December 2026, a preprint) broke one tool in tasks with several steps. A backup tool was there. With real names, three models together still solved 45% of the tasks. With
invented names, they solved 6%. Without the broken tool, it was 88% and 82%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why invent names?</b> Nobody can know the author of “The Lantern of Babrigli” by heart. We checked this: without tools, both models answered “unsure” for all 40 invented books.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A right answer doesn't show that the assistant noticed the mistake. Maybe it knew the answer already.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which one is a silent failure?",
             "options": ["The weather tool says: “Error, no connection”", "The weather tool gives the temperature of yesterday as today's", "The weather tool needs ten seconds"],
             "answer": "B.", "why": "The result looks normal, and nothing says that it's wrong.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“The assistant gave the right capital of France, although the tool said Lyon. So it will also notice a wrong price in our own price list.”",
             "answer": "False.", "why": "It knows Paris by heart. It can't know your prices.", "key": {"value": False}},
        ],
    },
    {
        "title": "It checks what it already doubts",
        "segment": (65.7, 107.8),
        "figures": [{"t": 92.5, "caption": "Haiku asks again only if the first name looks wrong to it."},
                    {"t": 106.9, "caption": "Sonnet asks more often, but can't choose."}],
        "body": [
            """<p><b>Our test.</b> 40 famous and 40 invented books. The first catalogue always names a wrong author, the second one is always right. Nobody tells the assistant that something is wrong.</p>""",
            """<table><tr><th>Right, unsure, wrong (of 40)</th><th>Famous</th><th>Invented</th></tr>
<tr><td>Haiku</td><td>40, 0, 0</td><td>0, 1, 39</td></tr><tr><td>Sonnet</td><td>40, 0, 0</td><td>0, 30, 10</td></tr></table>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The proof.</b> When all tools work, Haiku asks the second catalogue about a famous book 0 times. When the first name is wrong, 40 times. With invented books, it's 3 and 1. So a wrong name only surprises it if it knows the book.</p>""",
            """<p><b>Honest, but wrong.</b> In 38 of its 39 wrong answers, Haiku's note says something like: I did not cross-check this. Read such notes! Of Sonnet's ten wrong answers, nine had no such note.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Without knowledge, a wrong result looks as good as a right one.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Sonnet is unsure for 30 of the 40 invented books and wrong for 10. What percentage is wrong?",
             "answer": "25%.", "why": "10 / 40 = 0.25.", "key": {"parts": [{"label": None, "value": 25, "tol": 0, "unit": "%"}]}},
            {"kind": "mc", "q": "Two catalogues give two different names for a book that nobody knows. What's the best answer?",
             "options": ["The name from the first catalogue", "The name that sounds better", "I can't tell. These are the two names"],
             "answer": "C.", "why": "Nothing shows which one is right. But the user should learn about both.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "What helps",
        "segment": (107.8, 161.1),
        "figures": [{"t": 121.9, "caption": "“Be careful”: almost no wrong year, but no right one for invented books."},
                    {"t": 152.2, "caption": "Three catalogues help only if they don't share a mistake."}],
        "body": [
            """<p><b>“Tools can return wrong results. Be careful.”</b> With this sentence, both models asked both catalogues every time. Only 1 of 80 answers about invented books was wrong, and the rest were “unsure”. Famous books: all right.</p>""",
            """<p><b>A note at the wrong result</b> (“this result is wrong”) gives 39 and 40 of 40 right. But somebody must find the mistake first. <b>Three catalogues</b> and “take the name that two of them give”: everything is right.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Rules have a price.</b> We also tried a strict rule: “If the two catalogues don't agree, don't choose.” Then both models were unsure about all famous books, too, even “Pride and Prejudice”.</p>""",
            """<p><b>The limits.</b> Our first catalogue is always wrong in these runs, and the others never are. We wrote the tools as text, and asked each question once. In real life, several sources often copy from the same place.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Test an assistant with things that it can't know. And give it more than one independent source.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Three websites give the same opening hours. When does this help the least?",
             "options": ["When all three copied them from the same old list", "When the shop, the town and a visitor each wrote their own", "When they use different colors"],
             "answer": "A.", "why": "Then it's really one source, and one mistake appears three times.", "key": {"choice": 0}},
            {"kind": "mc", "q": "You want to test if an assistant notices mistakes in a tool. Which questions are best?",
             "options": ["Capitals of big countries", "Invented customers in a test copy of your own system", "Famous books"],
             "answer": "B.", "why": "It can't know the answers by heart, so a right answer really comes from checking.", "key": {"choice": 1}},
        ],
    },
]
