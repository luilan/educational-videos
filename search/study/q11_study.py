"""Study guide content for Find It: Search and Recommendations, episode 11: Better Together

Build:  python framework/study_guide.py search q11
Our numbers: code/q11_together (2 Jan 2027). Texts: the Cranfield collection.
"""

LESSON = {
    "series": "Find It: Search and Recommendations, From Scratch",
    "label": "Episode 11",
    "title": "Better Together",
    "tagline": "Two searches, and a careful reader",
    "duration": "2:15",
    "intro": """<p>Search by words and search by meaning each find good texts that the other one misses. Can we put them together? We try it with a weak and with a good partner. Then a language model reads the first 20 texts and picks the best ten.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (how to measure a search) and episode 9 (search by meaning). Code: <code>code/q11_together</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Add up the places",
        "segment": (7.5, 64.5),
        "figures": [{"t": 31.3, "caption": "An invented example: twice fifth beats once first."},
                    {"t": 54.4, "caption": "Good texts in the first ten, 113 questions."}],
        "body": [
            """<p><b>The problem.</b> The two searches give points on very different scales, so we can't just add them. We use the places instead. Each list gives a text 1 / (60 + place) points. A text that is fairly high in both lists beats one that is high in only one.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A weak partner.</b> With our own vectors from episode 9, the result went from 2.98 to 2.92 good texts in the first ten. That's no clear difference: 31 questions got better, and 34 got worse.</p>""",
            """<p><b>A good partner.</b> A small model that learned from very many texts (MiniLM) gets 3.29 alone. Together with the words, it's 3.45. That's clearly better than words alone: 48 questions got better, and 11 got worse. Compared with the trained model alone, the gain is small and not certain.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A good partner finds other things, and is also good itself.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Text A is in place 1 and place 100. Text B is in place 10 in both lists. Which one gets more points with 1 / (60 + place)?",
             "options": ["Text A", "Text B", "Both get the same"],
             "answer": "B.", "why": "A: 1/61 + 1/160 = 0.0226. B: 2/70 = 0.0286.", "key": {"choice": 1}},
            {"kind": "tf", "q": "If you add a second search, the result always gets better.",
             "answer": "False.", "why": "Our own vectors didn't help. A weak list also brings bad texts to the top.", "key": {"value": False}},
        ],
    },
    {
        "title": "A careful reader",
        "segment": (64.5, 96.4),
        "figures": [{"t": 85.0, "caption": "Each step adds about half a good text."},
                    {"t": 96.3, "caption": "Fast first, careful second."}],
        "body": [
            """<p><b>Reading.</b> We give a language model (Claude Haiku) the question and the first 20 texts. It picks the best ten, in order. The texts are shuffled, so it can't see our places.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result.</b> Now 3.96 of the first ten are good. The very first text is good for 93 of 113 questions, and for 78 with words alone.</p>""",
            """<p><b>A surprise.</b> With the 20 texts from words alone, the reader found fewer good texts (3.55), but its very first text was good a bit more often: for 99 questions. So the best list isn't the best in every measure.</p>""",
            """<p><b>Why only 20?</b> One question took about ten seconds. Reading all 1,400 texts for each question would take far too long. So the fast search chooses, and the careful reader only sees a few.</p>""",
            """<div class="box key"><b class="t">Key idea</b>First a fast search over everything, then a slow and careful look at the best few.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A reader needs half a second per text. How many seconds does it need for 20 texts?",
             "answer": "10 seconds.", "why": "20 × 0.5. For 1,400 texts, it would be 700 seconds.", "key": {"parts": [{"label": None, "value": 10, "tol": 0, "unit": "seconds"}]}},
            {"kind": "mc", "q": "Why do we shuffle the 20 texts before the language model reads them?",
             "options": ["It reads faster then", "So the order can't tell it which ones our search liked", "So it picks at random"],
             "answer": "B.", "why": "We want its own choice, and not a copy of our list.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "What a reader can't do",
        "segment": (96.4, 123.6),
        "figures": [{"t": 106.2, "caption": "Good texts in the first ten, at best."},
                    {"t": 114.9, "caption": "A public test can be known already."}],
        "body": [
            """<p><b>The limit.</b> On average, 4.5 good texts are among the first 20. Even a perfect reader would only reach 4.4 in the first ten. With a perfect search, 7.1 would be possible. The missing ones never reached the reader.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Two ways to get better.</b> You can take a better reader, or give it more texts. Here, the reader is already close to its limit (3.96 of 4.44). So more texts, or a better first search, could bring more. We didn't test that.</p>""",
            """<p><b>A warning.</b> The questions and their answers are from the 1960s, and they're public. The language model may have seen them in training. Then our number would be too good. We can't check that from outside. Your own questions are the better test.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A reader can only choose from what the first search found.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "There are 8 good texts for a question. The first search brings 3 of them into the first 20. How many good texts can a perfect reader put into the first ten?",
             "answer": "3.", "why": "It can't find the other 5, because it never sees them.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "texts"}]}},
            {"kind": "mc", "q": "A language model is very good on an old, public test. What's the best next step?",
             "options": ["Test it on new questions of your own", "Trust the number", "Repeat the same test"],
             "answer": "A.", "why": "New questions can't have been in its training texts.", "key": {"choice": 0}},
        ],
    },
]
