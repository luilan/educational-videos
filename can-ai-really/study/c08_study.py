"""Study guide content for Can AI Really…?, episode 8: Can AI Really Be Creative?

Build:  python framework/study_guide.py can-ai-really c08
Our numbers: code/c08_creative (22 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 8",
    "title": "Can AI Really Be Creative?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:33",
    "intro": """<p>A chatbot writes a story in seconds. Is it new, or a remix of what it has read? <b>Our verdict: partly.</b>
AI can write things that people enjoy, and even prefer. But left alone, it often returns to the same few ideas.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All our stories are in
<code>code/c08_creative</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode tests
Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "What readers think",
        "segment": (7.5, 56.1),
        "figures": [{"t": 39.3, "caption": "Poems: what people said, with and without a label."},
                    {"t": 55.9, "caption": "Trained writers, not knowing who wrote what."}],
        "body": [
            """<p>In a study from 2024, 1,634 people in the United States tried to tell poems by ten famous poets from poems by
ChatGPT. They were right 47 times in 100, a little worse than tossing a coin. In a second test with 696 people, ChatGPT's poems
were rated about 1 point higher on a 7-point scale. Most of these readers rarely read poetry.</p>""",
            """<p>The label mattered too. People who were told “this is by AI” gave ratings about 0.8 points lower than people who
were told “this is by a poet”, no matter who had really written the poem.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Trained writers judged differently. In a 2026 study, 28 of them compared short passages in the style of known
authors. Against an AI that only got instructions, they preferred the human text 83 times in 100. Against an AI trained on
all of an author's books, they preferred the AI 62 times in 100.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“People prefer it” depends on which people, which AI, and what they
were told. Ask all three.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Trained writers preferred the human text 83 times in 100. How many times in 100 did they prefer the AI?",
             "answer": "17.", "why": "100 − 83 = 17. They had to choose one of the two.",
             "key": {"parts": [{"label": None, "value": 17, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“Being told that a poem was by AI lowered the ratings only when it really was by AI.”",
             "answer": "False.", "why": "The label lowered the ratings of the famous poets' poems too.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Our test: thirty lighthouses",
        "segment": (57.2, 97.5),
        "figures": [{"t": 68.9, "caption": "Thirty new chats, one idea."},
                    {"t": 97.8, "caption": "One extra line, and the lighthouses are gone."}],
        "body": [
            """<p>We asked Claude Haiku 5.5 for “a short story, about 100 words” in 30 new chats. All 30 were about a lighthouse
keeper, 24 of them named Elias. When we then asked for “a completely different one”, 19 of 30 were called “The Clockmaker's
Daughter”. Claude Sonnet 5.5 also wrote 30 lighthouse stories out of 30.</p>""",
            """<p>You would not notice this in one chat. Each story is pleasant, and looks original. You only see the pattern when
you put many side by side. A chatbot writes by picking likely words, which may be why it drifts to the same places.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>One extra line changed a lot: “Surprise me: avoid the first ideas that come to mind.” None of the 30 new first
stories had a lighthouse. But some new habits appeared: 5 of them had bees or honey, and 5 were about lost things and the
office that keeps them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If you ask a general question, you get a common answer, and so does
everyone else. Bring your own idea, place or person.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "24 of 30 keepers were named Elias. How many out of 100 is that?",
             "answer": "80.", "why": "24 ÷ 30 = 0.8, so 80 in 100.",
             "key": {"parts": [{"label": None, "value": 80, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“You can miss this kind of sameness if you only read one story.”",
             "answer": "True.", "why": "One story shows you nothing about the other 29. You have to compare several.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Copying, and the best people",
        "segment": (98.8, 147.4),
        "figures": [{"t": 114.3, "caption": "Some chatbots hold large parts of a famous book."},
                    {"t": 127.7, "caption": "A word test with 100,000 people."}],
        "body": [
            """<p>Can AI repeat its reading? In tests from 2025, researchers gave chatbots the start of the first Harry Potter
book and kept asking for more. Gemini 2.5 Pro gave back 77% of the book nearly word for word, and Grok 3 gave 70%. Claude 3.7
Sonnet gave 96%, after they got around its safety rules. GPT-4.1 stopped after one chapter, at 4%.</p>""",
            """<p>This took a special method, not a normal chat. The researchers say their results don't show
which chatbot is riskier. But they do show that a chatbot can contain long pieces of real books.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>In another study, 100,000 people and many AI models had to name 10 words as different from each other as
possible. Several models beat the average person. The more creative half of the people still scored higher, on average, than
every model. The newest of those models are from June 2025, and it is a small test: it measures one part of creativity.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Ask a chatbot for a short story. Then ask for a completely
different one. Do the same in a new chat, and compare names, places and titles. Then add one detail from your own life, and
see what changes.</div>""",
            """<p><b>Sources.</b> Porter and Machery, Scientific Reports, Nov 2024 (ChatGPT 3.5). Chakrabarty and Dhillon, <i>Can
Good Writing Be Generative?</i>, CHI 2026, arXiv 2601.18353. <i>Extracting books from production language models</i>, arXiv
2601.02671, Jan 2026. <i>Divergent Creativity in Humans and Large Language Models</i>, Scientific Reports, Jan 2026, arXiv
2405.13012. Our test: 22 Dec 2026, 90 chats with two models by one company; others will give other stories.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A book has 300 pages, and a chatbot can give back 70% of it. About how many pages is that?",
             "answer": "About 210.", "why": "300 × 70 ÷ 100 = 210.",
             "key": {"parts": [{"label": None, "value": 210, "tol": 0, "unit": "pages"}]}},
            {"kind": "tf", "q": "“If AI beats the average person on a creativity test, it beats the most creative people too.”",
             "answer": "False.", "why": "In the study with 100,000 people, the more creative half scored higher than every model.",
             "key": {"value": False}},
        ],
    },
]
