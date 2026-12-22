"""Study guide content for Can AI Really…?, episode 6: Can AI Really Write Code?

Build:  python framework/study_guide.py can-ai-really c06
Our numbers: code/c06_code (22 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 6",
    "title": "Can AI Really Write Code?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:13",
    "intro": """<p>AI went from fixing 2% of the problems in a famous programming test to fixing 97%, in three years. So
will software write itself? <b>Our verdict: yes, AI can write code.</b> But software doesn't write itself yet: someone
still has to say what it should do, and check that it does.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed, and you don't have to read any code. Our
requests, sheets and every reply are in <code>code/c06_code</code>. This series is made with the help of Claude, an AI
model by Anthropic, and this episode tests Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "A famous test, and what it misses",
        "segment": (7.5, 57.6),
        "figures": [{"t": 32.8, "caption": "The best score in 2023 and in 2026."},
                    {"t": 57.2, "caption": "All ten passed the test. About half would be turned down."}],
        "body": [
            """<p>Code is a list of instructions for a computer. The test SWE-bench takes real problem reports from real
programs and asks AI to fix them. In October 2023, the best AI fixed 1.96% of 2,294 problems. In September 2026, the best
one fixed 97% of a checked set of 500 of them.</p>""",
            """<p>Two warnings. First, the problems and their fixes are public. In February 2026, OpenAI reported that every
leading model it tested could repeat parts of the test from memory. It also found that some of the test's own checks were
faulty, and it stopped using the test.</p>""",
            """<p>Second, passing isn't everything. The research group METR asked four people who look after such programs to
review 296 AI fixes that had passed. About half would not have been accepted. The reviewers were strict with people too:
they accepted 68% of the fixes that humans had written, and the “half” is adjusted for that. The AI models were from 2024
and 2025, so newer ones may do better.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>A test score tells you that something improved. It doesn't tell you
that the result is ready to use.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If an AI has already seen the answers to a test, its score can look better than its real skill.”",
             "answer": "True.", "why": "It's like a student who has seen the exam. That is one reason OpenAI stopped using the test.",
             "key": {"value": True}},
            {"kind": "number", "q": "A reviewer accepts 68 of 100 fixes written by people, and 34 of 100 written by an AI. Adjusted "
                                    "for how strict the reviewer is, what is the AI's score, in percent?",
             "answer": "50%.", "why": "34 ÷ 68 = 0.5. The AI's fixes are accepted half as often as the human ones.",
             "key": {"parts": [{"label": None, "value": 50, "tol": 0, "unit": "%"}]}},
        ],
    },
    {
        "title": "It works, until your sheet is odd",
        "segment": (58.1, 98.4),
        "figures": [{"t": 82.3, "caption": "The same 60 formulas, on sheets with one odd thing in them."},
                    {"t": 98.1, "caption": "A wrong total, and no error."}],
        "body": [
            """<p>A spreadsheet formula is a very small program. We asked Claude Haiku 5.5 for 20 of them in plain words, three
times each, and ran all 60 in a real spreadsheet. On tidy sheets, all 60 worked.</p>""",
            """<p>Then we ran the same formulas on sheets with one odd thing in them. Seven of the 60 gave a wrong answer: one
for a shift that went past midnight, three for an invoice with no due date, and three for an amount stored as text.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>In the sheet above, the total should be 220 and the formula says 100. Spreadsheets sometimes keep a number as
text, for example after copying it from a web page, and this formula skips text. Nothing on the sheet tells you. Two of the
seven replies had warned us about the problem, so read the whole reply, not just the formula.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“No error” doesn't mean “right answer”.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "60 formulas, 7 of them wrong on the awkward sheets. How many were right?",
             "answer": "53.", "why": "60 − 7 = 53.",
             "key": {"parts": [{"label": None, "value": 53, "tol": 0, "unit": "formulas"}]}},
            {"kind": "number", "q": "A list has these paid amounts: 40, 25 and 35, and the 25 is stored as text. The formula skips "
                                    "text. What total does it show?",
             "answer": "75.", "why": "40 + 35 = 75. The real total is 100, and no error appears.",
             "key": {"parts": [{"label": None, "value": 75, "tol": 0, "unit": ""}]}},
        ],
    },
    {
        "title": "Say what's odd, then check",
        "segment": (98.9, 127.5),
        "figures": [{"t": 107.6, "caption": "One more sentence in the request."},
                    {"t": 117.0, "caption": "Our verdict."}],
        "body": [
            """<p>We asked for the same formulas again and added one sentence that said what was odd, such as “one amount is
stored as text”. On the awkward sheets, 59 of 60 were right. The AI could do it. It just didn't know our sheet.</p>""",
            """<p>The one that failed was wrong on the tidy sheet too, which is why you still test. The same goes for bigger
programs: the person who asks knows things the AI doesn't, and has to check the result.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Ask a chatbot for a formula you need. Test it on a row where
you already know the answer. Then test it on the strangest row you have: an empty cell, a date in another year, a number
typed as text. If it fails, tell the chatbot what is in that row and ask again.</div>""",
            """<p><b>Sources.</b> <i>SWE-bench</i>, arXiv 2310.06770, Oct 2023. Vals AI, SWE-bench Verified, 1 Sep 2026.
OpenAI, <i>Why SWE-bench Verified no longer measures frontier coding capabilities</i>, 23 Feb 2026. METR, <i>Many
SWE-bench-passing PRs would not be merged into main</i>, 10 Mar 2026. Our test: 22 Dec 2026, one model and 20 requests, run
in LibreOffice; other models and requests will give other numbers.</p>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a formula gives the right answer on one row, it will be right on every row.”",
             "answer": "False.", "why": "All 60 worked on the tidy sheets, and 7 failed on the awkward ones.",
             "key": {"value": False}},
            {"kind": "tf", "q": "“Telling the chatbot what is unusual in your data can fix a formula.”",
             "answer": "True.", "why": "On the awkward sheets, it went from 53 right to 59 right out of 60.",
             "key": {"value": True}},
        ],
    },
]
