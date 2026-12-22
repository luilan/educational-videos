"""Study guide content for Can AI Really…?, episode 9: Can AI Really Work on Its Own?

Build:  python framework/study_guide.py can-ai-really c09
Our numbers: code/c09_agents (22 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 9",
    "title": "Can AI Really Work on Its Own?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:32",
    "intro": """<p>An <b>agent</b> is an AI tool that does a job for you, with your files, your email or your computer. Can you leave
it alone? <b>Our verdict: partly.</b> It can finish long jobs alone, but not every time. Check the result, and give it access only
to what it needs.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All our questions and answers are in
<code>code/c09_agents</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode tests
Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "How long a job can it finish?",
        "segment": (7.5, 65.3),
        "figures": [{"t": 45.6, "caption": "Each dot is one AI model. Orange: success half the time. Blue: 8 times out of 10."},
                    {"t": 65.0, "caption": "Real freelance projects, judged by people."}],
        "body": [
            """<p>A research group called METR gives AI models software jobs, and measures each job by the time a human expert
needs for it. In May 2024, the best model could do jobs of about 7 minutes. By April 2026, the best one was at about 16 hours, or
more: above 16 hours, METR says its tests are not reliable.</p>""",
            """<p>But that is the length at which the AI succeeds <b>half the time</b>. For success 8 times out of 10, the same
model's limit was about 3 hours. When someone says “this AI can do a 16-hour job”, ask how often.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Jobs outside software tell a similar story. The Remote Labor Index uses 240 real freelance projects, such as
videos, designs and floor plans. People judge whether a client would accept the result. The best AI passed 2.5% in October 2025 and
41% in November 2026. That is fast progress, and still more than half failed.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“It can do it” and “it does it every time” are two different claims.
Before you leave an agent alone, you need the second one.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An AI succeeds 8 times out of 10 at a certain kind of job. You give it 50 of these jobs. About how many will fail?",
             "answer": "About 10.", "why": "It fails 2 times out of 10, and 50 × 2 ÷ 10 = 10.",
             "key": {"parts": [{"label": None, "value": 10, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“A 16-hour limit in METR's test means that the AI works for 16 hours.”",
             "answer": "False.", "why": "The hours are the time a human expert needs. The AI is usually faster.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Small mistakes add up",
        "segment": (65.8, 111.6),
        "figures": [{"t": 89.8, "caption": "Haiku: the same kind of steps, a longer job."},
                    {"t": 111.4, "caption": "A stronger model, the same 120 steps."}],
        "body": [
            """<p>We gave Claude Haiku 5.5 a guest list of ten names and small steps to follow: swap two names, move one, sort by
length. With 10 steps, 28 of 30 chats got every step right. With 120 steps, 14 of 30 did.</p>""",
            """<p>It was not careless: about 99 of every 100 steps were right. But 120 steps give a rare mistake many chances to
happen. And the next steps then start from a wrong list.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>In one chat, Haiku noticed at the end that Ethan was on the list twice. It pointed to our step 104, which added
him. Without its own mistake at step 56, Ethan would already have been off the list. So an AI's explanation of what went wrong
needs checking too.</p>""",
            """<p>A stronger model, Claude Sonnet 5.5, did the same 120 steps without one mistake, in 30 chats out of 30.
This is one small kind of task, and real jobs are messier.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The longer the job, the more often you should check. It is easier to fix a
mistake at step 10 than at step 100.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An AI gets 99 of every 100 steps right. How many mistakes would you expect in a job of 300 steps?",
             "answer": "About 3.", "why": "1 mistake per 100 steps, and 300 ÷ 100 = 3.",
             "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“In our test, the choice of model made a big difference on the long job.”",
             "answer": "True.", "why": "Haiku got every step right in 14 of 30 chats, and Sonnet in 30 of 30.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "What can it touch?",
        "segment": (112.1, 147.0),
        "figures": [{"t": 126.0, "caption": "Nine seconds, and the data was gone (it was recovered later)."},
                    {"t": 147.3, "caption": "A ten-step test you can do today."}],
        "body": [
            """<p>A chatbot that is wrong gives you a wrong answer. An agent that is wrong can act on it. On 24 April 2026, a coding
agent working for a small company, PocketOS, ran into a problem and decided to fix it by deleting some storage. That storage held
the company's live database and its backups. It took nine seconds, and nobody had asked for it. The cloud provider later
restored the data.</p>""",
            """<p>The agent had found a digital key in an unrelated file, and that key could delete everything. This is one case,
reported by the company's founder. It doesn't tell us how often such things happen, but it shows what to ask first: what can
this agent reach?</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Give an agent access only to what the job needs. Work on a copy when
you can, and let it ask you before it deletes, pays or sends anything.</div>""",
            """<div class="box key"><b class="t">Try it yourself</b>Give a chatbot a list of ten names and ten small changes to
make. Ask for the full list after every step, and check each step yourself. If all ten are right, try thirty.</div>""",
            """<p><b>Sources.</b> METR, <i>Task-Completion Time Horizons of Frontier AI Models</i>, metr.org/time-horizons, last
updated 8 Sep 2026. <i>Remote Labor Index</i>, arXiv 2510.26787, Oct 2025; newest result on remotelabor.ai (41.25%, Claude Fable 5.2),
announced 10 Nov 2026. Live Science, 29 Apr 2026, on PocketOS; the agent was Cursor, running Claude Opus 4.6. Our test: 22 Dec
2026, 120 chats with two models by one company.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An agent answers 200 emails for you and gets 98 of every 100 right. How many wrong emails go out if nobody checks?",
             "answer": "About 4.", "why": "2 wrong per 100, and there are 2 hundreds: 2 × 2 = 4.",
             "key": {"parts": [{"label": None, "value": 4, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“If an agent only needs to read your calendar, it is fine to give it full access to your computer.”",
             "answer": "False.", "why": "Give it only what the job needs. Then a mistake can only reach the calendar.",
             "key": {"value": False}},
        ],
    },
]
