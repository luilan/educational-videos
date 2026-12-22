"""Study guide content for Can AI Really…?, episode 14: Can AI Really Keep Getting Better?

Build:  python framework/study_guide.py can-ai-really c14
Our test: code/c14_better. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 14",
    "title": "Can AI Really Keep Getting Better?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:42",
    "intro": """<p>AI has become better very quickly. Will that go on? <b>Our verdict: we don't know yet.</b> The progress so far is
real and well measured. But some records say less than they seem to, and nobody can measure the future.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All clocks and answers of our test are in
<code>code/c14_better</code>. This series is made with the help of Claude, an AI model by Anthropic, a company that sells AI. Our test
used Claude models too. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "The progress is real",
        "segment": (7.5, 63.6),
        "figures": [{"t": 34.6, "caption": "ClockBench, a public test with difficult clocks."},
                    {"t": 63.1, "caption": "Epoch's combined score. Orange: the newer kind of model."}],
        "body": [
            """<p><b>Reading a clock.</b> In September 2025, the best AI got 13% on ClockBench, a public test with difficult clocks. In
March 2026 it was 51%, and in December 2026 88%. The average person gets 91%.</p>""",
            """<p><b>Our own test.</b> We drew 100 simple clocks, so no AI could have seen these pictures before. Claude Haiku 4.5, from
October 2025, read 3 of them correctly. Claude Haiku 5.5 read 98. An answer that was one minute off still counted as correct. (The clock
at the start of the video shows 5:21. The older model said 8:20.)</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Many tests together.</b> The research group Epoch combines many tests into one score. Since September 2024, when the
first “reasoning” models came out, the best score has grown by 14 points a year. These models work through a problem in steps before they
answer. The best models without this grew by 6 points a year.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“AI can't do that” has a date on it. Always ask when it was tested, and with
which model.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A score grows by 14 points a year. How many points is that in two and a half years, if nothing changes?",
             "answer": "35 points.", "why": "14 × 2.5 = 35. The words “if nothing changes” are the weak spot.",
             "key": {"parts": [{"label": None, "value": 35, "tol": 0, "unit": "points"}]}},
            {"kind": "tf", "q": "“An article from September 2025 says that AI can't read clocks. So AI can't read clocks today.”",
             "answer": "False.", "why": "The best score went from 13% to 88% in about 15 months.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "What a record really tells you",
        "segment": (63.6, 108.0),
        "figures": [{"t": 77.4, "caption": "Red: problems with a faulty test or description."},
                    {"t": 90.5, "caption": "Two reasons for a higher score."}],
        "body": [
            """<p><b>The test can be faulty.</b> SWE-bench Verified is a famous programming test with 500 problems. In February 2026,
OpenAI checked 138 of them, which its AI had often failed. In 59.4% of these, the test or the description was faulty, so a good solution
could be marked as wrong.</p>""",
            """<p><b>The AI may have seen the answers.</b> The problems are public, so they can end up in the texts an AI learns from.
OpenAI found that every top model it tested, its own included, had seen at least some of the problems or solutions. It has stopped
reporting this score.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>One test isn't everything.</b> Epoch found clear jumps in programming and maths. There, a computer can check an answer
in seconds, so an AI can practise a lot. For other tasks, the jump may be smaller. In a 2025 contest with simulated homes, the best
team's robot software completed only 12% of the household tasks.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A higher score can mean a better student, or a student who has seen the exam.
New questions that nobody has published show the difference.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An AI solves 90 of 100 old, public questions, but only 60 of 100 new questions of the same difficulty. How many of the 90 points may come from having seen the exam?",
             "answer": "30.", "why": "90 − 60 = 30. The score on new questions is the better guide.",
             "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“A faulty test can make an AI look worse than it is.”",
             "answer": "True.", "why": "If the test rejects good solutions, the AI loses points it earned.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Will it go on?",
        "segment": (108.0, 157.7),
        "figures": [{"t": 121.7, "caption": "Two views. The lines are a sketch, not data."},
                    {"t": 136.7, "caption": "What ×3.5 a year means after three years."}],
        "body": [
            """<p><b>Maybe not.</b> In February 2026, three researchers looked at the same numbers that others used to predict very fast
growth. They showed that a curve that soon becomes flat fits them as well. They didn't claim that this will happen, only that it is
possible.</p>""",
            """<p><b>No slowdown so far.</b> In November 2026, the research group METR published new measurements. It sees “moderate
evidence against a general deceleration”: probably no general slowdown yet. It also says that top models are getting harder to
measure.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The limits.</b> The cost of training a top model has been rising 3.5 times a year. At that speed, it is 43 times higher
after three years. Epoch expects electricity to be the first limit, but thinks that growth until 2030 is possible. New ideas could make
training cheaper, but nobody knows when they will come.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Find a headline about a new AI record. What did the test measure? Who
ran it: the company that sells the AI, or somebody else? And could the AI have seen the answers before?</div>""",
            """<p><b>Sources.</b> The Decoder, 14 September 2025, on ClockBench. Stanford AI Index Report 2026, chapter 2. clockbench.ai,
leaderboard, read on 22 December 2026. Epoch AI, 1 September 2026, “The ECI frontier has advanced by 14 points per year since the
introduction of reasoning models”; 16 April 2026, “Have AI capabilities accelerated?”; 5 November 2026, “Trends in AI”; 20 August 2024,
“Can AI scaling continue through 2030?”. OpenAI, 23 February 2026, “Why SWE-bench Verified no longer measures frontier coding
capabilities”. Ge, Bastani and Bastani, February 2026, arXiv 2602.04836. METR, 20 November 2026, update on AI capability
measurement.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Something costs 10 million dollars, and the cost doubles every year. What does it cost after four years, in millions?",
             "answer": "160 million dollars.", "why": "10 → 20 → 40 → 80 → 160. Growth like this can't go on forever.",
             "key": {"parts": [{"label": None, "value": 160, "tol": 0, "unit": "million dollars"}]}},
            {"kind": "tf", "q": "“If a line has gone up for three years, that proves it will go up next year.”",
             "answer": "False.", "why": "It makes it more likely, but it isn't proof. The February study shows that the same numbers can fit a curve that becomes flat.",
             "key": {"value": False}},
        ],
    },
]
