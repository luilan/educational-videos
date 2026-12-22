"""Study guide content for Can AI Really…?, episode 7: Can AI Really See and Hear?

Build:  python framework/study_guide.py can-ai-really c07
Our numbers: code/c07_see (22 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 7",
    "title": "Can AI Really See and Hear?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:38",
    "intro": """<p>You may have heard that AI can't count the legs on a dog. In 2025 that was often true. Much has changed
since. <b>Our verdict: partly.</b> AI sees far better than it did a year ago, and it hears clear speech well. But it can
still miss what is really there.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All 50 of our pictures, and every reply, are
in <code>code/c07_see</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode tests
Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "What changed in a year",
        "segment": (7.5, 49.4),
        "figures": [{"t": 32.1, "caption": "2025: well-known things with one change."},
                    {"t": 49.1, "caption": "The same two tests, a year later."}],
        "body": [
            """<p>In May 2025, researchers took pictures of well-known things and changed one detail: a dog with five legs, a
flag with an extra stripe. Five leading AI models got every original picture right. On the changed ones, they were right 17
times in 100 on average. Most of the wrong answers were the usual number, such as four legs.</p>""",
            """<p>In October 2026, the same researchers reported a newer model, GPT-6 Astra: 84 in 100. Clocks tell a similar
story. On the test ClockBench, the best AI went from 13% in 2025 to 88% in December 2026. The average person gets 91%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Look at the date on any claim about what AI can't do. A true
statement from last year can be wrong today.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "On clocks, the average person gets 91% right and the best AI gets 88%. How many percentage "
                                    "points apart are they?",
             "answer": "3.", "why": "91 − 88 = 3. In 2025, the best AI had only 13%.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "points"}]}},
            {"kind": "tf", "q": "“In 2025, the models failed because they could not recognise a dog or a flag.”",
             "answer": "False.", "why": "They got all the original pictures right. They missed the change, and mostly gave the usual number.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Our test: good at counting, with odd gaps",
        "segment": (49.9, 91.7),
        "figures": [{"t": 76.0, "caption": "The one familiar thing it missed."},
                    {"t": 91.4, "caption": "Two puzzles it got wrong three times out of three."}],
        "body": [
            """<p>We drew ten familiar things, first the usual way and then with something extra, and ten pictures with 4 to 46
scattered apples. We showed each one to Claude Haiku 5.5 in three new chats. It got 87 of 90 right, including every apple.</p>""",
            """<p>The three misses were one picture: a guitar with seven strings. It said six each time, and once it added that
six “is the standard number for a guitar”. We can't see inside its reasoning, but that is what you would expect if it
answered from habit. Asking it to “count only what is really drawn” did not help.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Then came ten clocks and ten tangles of lines. It read 26 of 30 clocks to the exact minute (one of the misses
was off by a single minute) and followed 22 of 30 lines to the right end. On the clock above, it swapped the two hands every
time: 11:39 became 7:58.</p>""",
            """<div class="box key"><b class="t">Key idea</b>AI can be excellent at one visual task and unreliable at another
that looks just as easy to you.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A tangle has four possible ends. If you guessed blindly on 100 tangles, about how many would "
                                    "you get right?",
             "answer": "About 25.", "why": "100 ÷ 4 = 25. Claude got 22 of 30, about 73 in 100, so it was doing much more than guessing.",
             "key": {"parts": [{"label": None, "value": 25, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“An AI that counts 46 apples correctly will also count seven guitar strings correctly.”",
             "answer": "False.", "why": "In our test it got the apples right three times out of three, and the strings wrong three "
                                         "times out of three.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Video and speech",
        "segment": (92.2, 153.2),
        "figures": [{"t": 118.6, "caption": "One system, three situations."},
                    {"t": 134.5, "caption": "A study from 2020: not everyone is heard equally."}],
        "body": [
            """<p>In a test from April 2026 with 800 videos and 3,200 questions, people got 95% right. The best AI got 66%.</p>""",
            """<p>For speech, the setting matters most. IBM reports these figures for one of its 2026 systems. When someone reads
a book aloud, it gets about 1 word in 100 wrong. In a meeting with headsets, 8. In the same kind of meeting with one
microphone in the room, 20.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>The speaker matters too. In 2020, a study in the United States tested systems from Amazon, Apple, Google, IBM
and Microsoft. They got 19 words in 100 wrong for white speakers and 35 for Black speakers. The systems have changed since
then, and we don't know today's gap, so test one with your own voice before you rely on it.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Take a photo of a full shelf or drawer. Ask a chatbot how
many of one thing there are. Then count them yourself. Try again with things that overlap or are partly hidden. (Our own
test used simple drawings, so a real photo may be harder.)</div>""",
            """<p><b>Sources.</b> <i>Vision Language Models are Biased</i>, arXiv 2505.23941, May 2025, and
vlmsarebiased.github.io, Oct 2026. clockbench.ai, read on 22 Dec 2026. <i>Video-MME-v2</i>, arXiv 2604.05015, Apr 2026
(average accuracy, with sound; the best AI was Gemini 3 Pro). IBM, Granite Speech 4.1 2B NAR model card, Apr 2026. Koenecke
and others, <i>Racial disparities in automated speech recognition</i>, PNAS, 2020. Our test: 22 Dec 2026, one model and 50
pictures; other models and pictures will give other numbers.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A system gets 20 words in 100 wrong. You record a meeting of 3,000 words with one microphone in the "
                                    "room. About how many words will be wrong?",
             "answer": "About 600.", "why": "3,000 × 20 ÷ 100 = 600. With headsets, at 8 in 100, it would be about 240.",
             "key": {"parts": [{"label": None, "value": 600, "tol": 0, "unit": "words"}]}},
            {"kind": "tf", "q": "“A low error rate on audiobooks tells you how well a system will do in your meetings.”",
             "answer": "False.", "why": "The same system went from 1 wrong word in 100 to 8 or 20 in meetings.",
             "key": {"value": False}},
        ],
    },
]
