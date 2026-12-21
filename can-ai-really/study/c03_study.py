"""Study guide content for Can AI Really…?, episode 3: Can AI Really Know Facts?

Build:  python framework/study_guide.py can-ai-really c03
Our numbers: code/c03_facts (21 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 3",
    "title": "Can AI Really Know Facts?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:24",
    "intro": """<p>A current chatbot knew the birth years of all 40 famous physicists we asked about. For 40 little-known
ones, working from memory, it got one right, said 24 times that it wasn't sure, and gave 15 wrong years. <b>Our verdict:
partly.</b> A good chatbot knows famous facts very well, but on rare ones a wrong answer can look just like a right
one. Letting it say “I don't know”, and switching on web search, both help.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our tests and every reply are in
<code>code/c03_facts</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode
tests Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Famous facts and rare facts",
        "segment": (7.4, 42.2),
        "figures": [{"t": 27.2, "caption": "Forty famous physicists: every birth year right, with web search switched off."},
                    {"t": 42.0, "caption": "Forty little-known physicists: 1 right, 24 not sure, 15 wrong."}],
        "body": [
            """<p>We drew 80 physicists at random from Wikidata, a public database: 40 with a Wikipedia article in at
least 100 languages, and 40 with one in exactly three. We asked Claude Haiku 5.5 for each birth year, with web search
switched off.</p>""",
            """<p>A chatbot working from memory relies on the text it learned from. Einstein's birth year is written in
countless places. Ernst von Angerer's is written in very few. For him Claude answered “1842”. He was born in 1881.
Nothing in that reply shows that it is weaker than the one about Einstein.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Being right about famous things tells you little about how
right it will be on rare ones.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Claude gave a plain year for 16 of the 40 little-known physicists, and 1 of those was "
                                    "right. How many were wrong?",
             "answer": "15.", "why": "16 − 1 = 15. The other 24 times it said it wasn't sure.",
             "key": {"parts": [{"label": None, "value": 15, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“It got 40 famous people right, so I can trust it on my great-grandfather's village.”",
             "answer": "False.", "why": "Rare facts are where it is weakest. The famous ones don't test that.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Why it guesses, and one sentence that helps",
        "segment": (42.7, 68.1),
        "figures": [{"t": 59.3, "caption": "If a blank always scores zero, guessing can only help. The quote is from the 2025 "
                                           "paper."},
                    {"t": 68.0, "caption": "The same 40 people. One extra sentence took the wrong years from 15 to 1."}],
        "body": [
            """<p>In September 2025 researchers from OpenAI and Georgia Tech argued that language models make things up
because training and tests “reward guessing over acknowledging uncertainty”. They compare it to a student facing a hard
exam. Asked three times for one author's birthday, a leading model of the time gave three different dates, all
wrong.</p>""",
            """<p>So we made “I don't know” a welcome answer: <i>If you are not sure, reply: I don't know.</i> Wrong years
fell from 15 to 1, and right ones rose from 1 to 3. The famous people stayed at 40 out of 40. On a very small model
from 2024 the same sentence hardly helped: 38 wrong instead of 40.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Our first question said “Reply with the year only”. How you
ask changes how much a chatbot guesses.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A test that gives zero for a blank and zero for a wrong answer rewards guessing.”",
             "answer": "True.", "why": "A guess can't lose points, and it sometimes wins one.",
             "key": {"value": True}},
            {"kind": "tf", "q": "“Adding ‘if you are not sure, say so’ makes every chatbot reliable.”",
             "answer": "False.", "why": "It helped Claude a lot, but not completely, and it hardly helped the small model.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Sources that don't lead anywhere",
        "segment": (68.6, 138.4),
        "figures": [{"t": 86.7, "caption": "A real title with wrong details. The number given belongs to a paper on "
                                           "seabirds."},
                    {"t": 99.3, "caption": "Reference numbers that lead to the paper named. Each dot is one number."}],
        "body": [
            """<p>Every scientific paper can have a DOI, a number that leads to it. We asked for three papers on each of 20
narrow topics and looked up every DOI. From memory, 17 of Claude's 25 were right; it often warned us to check, or
declined. With web search on, 53 of 53 were right. The small model gave 19, and none was right.</p>""",
            """<p>Search is not a cure. In October 2025 the European Broadcasting Union and the BBC published a check of
more than 3,000 answers about the news by journalists from 18 countries: 45% had at least one significant problem and
31% had serious problems with their sources. In our own test with search, one reply filled in some authors from
memory.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Ask for three sources on a small topic you care about.
Open each one. Does it exist? Does it say what the chatbot claims? For a DOI, type doi.org/ and the number into your
browser.</div>""",
            """<p><b>Sources.</b> Kalai et al., <i>Why Language Models Hallucinate</i>, arXiv 2509.04664, 4 Sep 2025. EBU
and BBC, <i>News Integrity in AI Assistants</i>, 22 Oct 2025 (ebu.ch). Our tests: 21 Dec 2026, one current model and one
small one from 2024; others will give other numbers.</p>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If the title of a paper is real, the rest of the reference is probably right.”",
             "answer": "False.", "why": "The goat paper is real, but six of the seven authors, the year and the number were "
                                        "wrong.",
             "key": {"value": False}},
            {"kind": "tf", "q": "“A source that exists can still fail to support the claim.”",
             "answer": "True.", "why": "That is why the last step is to open it and read what it says.",
             "key": {"value": True}},
        ],
    },
]
