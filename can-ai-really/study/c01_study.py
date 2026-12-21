"""Study guide content for Can AI Really…?, episode 1: Can AI Really Think?

Build:  python framework/study_guide.py can-ai-really c01
Our numbers: code/c01_think (21 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 1",
    "title": "Can AI Really Think?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:33",
    "intro": """<p>“It thinks” and “it only predicts the next word” are both too simple. A chatbot does write one word
at a time, and each word is picked from a list of chances. But working through steps clearly helps it: our small model
solved 1 of 200 problems straight away and 163 of 200 when it wrote the steps first. <b>Our verdict: partly.</b> It does
more than guess words, but that doesn't make it a mind like yours.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our tests and every reply are in
<code>code/c01_think</code>. This series is made with the help of Claude, an AI model by Anthropic; this episode tests
Claude and quotes a study by Anthropic, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "One word at a time",
        "segment": (7.4, 59.2),
        "figures": [{"t": 33.5, "caption": "The five most likely next words after “The cat sat on the”, from a small "
                                           "open model."},
                    {"t": 58.5, "caption": "Claude Haiku 5.5, three separate chats: three stories, but Paris every "
                                           "time."}],
        "body": [
            """<p>A chatbot builds its reply one word (or piece of a word) at a time. For each step it gives every
possible next word a chance, picks one, adds it to the text, and starts again. After “The cat sat on the”, our small
model gave <i>couch</i> 8%, <i>bed</i> 6% and <i>window</i> 5%.</p>""",
            """<p>It learned those chances by reading huge amounts of text and guessing what comes next. After that it
was trained further to answer questions and be helpful. Because words are picked by chance, the same request can give
different answers. When one answer is far more likely than the rest, you get the same one every time.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>“It predicts the next word” is true. It tells you how the
answer is written, not how good the answer can be.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A chatbot that works normally can give two different answers to the same question.”",
             "answer": "True.", "why": "Words are picked by chance, so different answers are normal.", "key": {"value": True}},
            {"kind": "tf", "q": "“A chatbot that says Paris three times out of three has proved that Paris is right.”",
             "answer": "False.", "why": "Giving the same answer again shows the model finds it very likely. A model can "
                                        "also repeat a wrong answer. You need another source to check.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The steps do real work",
        "segment": (59.2, 99.1),
        "figures": [{"t": 81.0, "caption": "Same model, same 200 problems: 1 right straight away, 163 right with the "
                                           "steps written first."},
                    {"t": 98.5, "caption": "The model had planned to end its line on “rabbit”. With that idea blocked, "
                                           "it ended a new line on “habit”."}],
        "body": [
            """<p>We gave a small open model (Qwen2.5-0.5B-Instruct) 200 made-up word problems. Made to answer straight
away, it got 1 right. Allowed to write out the steps first, it got 163 right. It was predicting one word at a time in
both cases, but each step it wrote gave it something to build the next one on.</p>""",
            """<p>Some of the work never appears in the reply. In March 2025 Anthropic published a study of its own
model, Claude (“Tracing the thoughts of a large language model”). While writing a rhyme, the model had a planned ending,
“rabbit”, before it began the second line. When the researchers blocked that idea, it wrote a new line ending in
“habit”. They also say their method sees only a fraction of what the model computes.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Predicting words well can require working things out on the
way.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "163 of 200 problems were right with the steps written out. What percentage is that? "
                                    "(one decimal)",
             "answer": "81.5%.", "why": "163 / 200 = 0.815.",
             "key": {"parts": [{"label": None, "value": 81.5, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“Our test shows that every chatbot fails word problems unless it writes out the steps.”",
             "answer": "False.", "why": "It was one small model and one kind of problem. Larger models can solve these "
                                        "easily.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The other side, and the verdict",
        "segment": (99.1, 149.0),
        "figures": [{"t": 118.0, "caption": "Apple's 2025 study found a “complete accuracy collapse” on bigger puzzles; "
                                            "a critic questioned the test."},
                    {"t": 136.8, "caption": "Our verdict: partly."}],
        "body": [
            """<p>In June 2025 Apple researchers (“The Illusion of Thinking”) tested models that reason step by step on
puzzles of growing size. Past a certain size, the models stopped getting them right. Days later a critic, A. Lawsen,
replied that some of the puzzles were impossible to solve and that some answers were too long for the space the models
had. The debate is still open.</p>""",
            """<p>So the answer depends on the word “thinking”. If it means working through steps to reach an answer, we
can measure that, and it happens. If it means having an inner experience, none of these tests can show it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Ask any chatbot for a two-sentence story, in three
new chats. Then ask for the capital of France, three times. What changes, and what doesn't? When we asked for just a
cat's name, we got the same name three times, so use a request with room for variety.</div>""",
            """<p><b>Sources.</b> Anthropic, <i>Tracing the thoughts of a large language model</i>, 27 Mar 2025
(anthropic.com/research). Shojaee et al., <i>The Illusion of Thinking</i>, arXiv 2506.06941, Jun 2025. Lawsen,
<i>Comment on The Illusion of Thinking</i>, arXiv 2506.09250, Jun 2025; its first version listed the AI model Claude as
a co-author. Our tests: 21 Dec 2026.</p>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The critic's reply proves that AI models can reason without limits.”",
             "answer": "False.", "why": "It says the test had problems. That weakens one piece of evidence; it does not "
                                        "prove the opposite.",
             "key": {"value": False}},
            {"kind": "tf", "q": "“The tests in this episode cannot tell us whether a model has an inner experience.”",
             "answer": "True.", "why": "They measure whether answers are right, not whether anything is felt.",
             "key": {"value": True}},
        ],
    },
]
