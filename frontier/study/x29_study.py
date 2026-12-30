"""Study guide content for The Frontier, episode 29: It Worked Last Time.

Build:  python framework/study_guide.py frontier x29
Paper numbers: arXiv 2612.44139 (28 Dec 2026), abstract, Tables 4 and 5. Our numbers: code/x29_booked (30 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 29",
    "title": "It Worked Last Time",
    "tagline": "Does an old success make an AI pick the wrong note?",
    "duration": "2:34",
    "intro": """<p>An assistant remembers earlier cases, and also how they ended. When a new case comes, it must find the notes that fit. In our test, the word
“booked” brought a wrong note in for 46 of 100 guests, and only for 5 when the same note said “not booked”. A clear rule stopped this
completely.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 12 (notes that the agent manages) and 23 (one bad note) of this series
help. Code and all notes and answers: <code>code/x29_booked</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "“It worked” is not “it fits”",
        "segment": (7.5, 40.3),
        "figures": [{"t": 30.0, "caption": "The success moves to a request that doesn't fit."},
                    {"t": 34.8, "caption": "Good recommendations fall by half."}],
        "body": [
            """<p><b>Two questions.</b> A note in an agent's memory can answer two questions. Is this case like the new one? And how did it end? The
answer to the second question says nothing about the first. A guest who wanted a cheap room and didn't book still wanted a cheap room.</p>""",
            """<p><b>The paper.</b> Wang and others (arXiv 2612.44139, 28 December 2026, a preprint) used dialogues about hotels and restaurants. A model
sees four old requests, and must keep every one that fits the new traveller. Then it recommends a place, but only from what it kept.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result.</b> They moved the label “success” from a request that fits to one that doesn't. For three models together, good
recommendations fell from 72 to 36 of 78. In every loss, the last suitable place was removed in the first step. Often the model had correctly
rejected the note with the success, and still dropped the right one. The strongest model that they tested was hardly affected.</p>""",
            """<div class="box key"><b class="t">Key idea</b>An old result tells you how a case ended. It doesn't tell you whether the case is like the
new one.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In the paper, good recommendations fell from 72 to 36 of 78. What percentage of the 78 was still good? (nearest whole percent)",
             "answer": "46%.", "why": "36 / 78 = 0.462.", "key": {"parts": [{"label": None, "value": 46, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“If a model correctly rejects a wrong note, then the label on this note did no harm.”",
             "answer": "False.", "why": "In the paper, the label on a rejected note could still make the model drop another note, the right one.", "key": {"value": False}},
        ],
    },
    {
        "title": "Our hotel desk",
        "segment": (40.8, 106.4),
        "figures": [{"t": 79.8, "caption": "One word on note 3 changed. Now the right note is gone."},
                    {"t": 92.8, "caption": "The right note is rarely lost, but wrong notes come in."}],
        "body": [
            """<p><b>Setup.</b> We made 100 guests. Each wants a price, an area and a kind of house. One of four notes has all three right. The others
differ in one thing. Claude picks the notes to keep, and a second call recommends a hotel from them. We asked simply: which notes should we keep for the new
guest? The requests are always the same. Only “booked” and “not booked” change.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Wrong notes come in.</b> When one wrong note said “not booked”, Sonnet kept it for 5 guests. When it said “booked”, for 46.
For Haiku, the smaller model, it was 24 and 42.</p>""",
            """<p><b>The right note is rarely lost.</b> When the wrong note was booked, Sonnet lost the right one for 6 guests, and Haiku for 1. At the
end, 90 guests got the right hotel from Sonnet. When the right note was booked, it was 99. So the harm is real, but much smaller than in the paper. The models
and the notes are different, so we can't say which of them is the reason.</p>""",
            """<div class="box key"><b class="t">Key idea</b>To test what a label does, change only the label. Then every difference comes from it
(or from chance).</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "By how many guests did the right hotel become rarer for Sonnet, when the booking moved from the right note to a wrong one?",
             "answer": "9.", "why": "99 − 90 = 9 of 100 guests.", "key": {"parts": [{"label": None, "value": 9, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Why did we keep the requests and their order the same in all versions?",
             "options": ["To save time", "So that a difference can only come from the results or from chance", "Because the models can't read long notes"],
             "answer": "B.", "why": "If the requests changed too, we couldn't know which change made the difference.",
             "key": {"choice": 1}},
        ],
    },
    {
        "title": "Match first, then look at the results",
        "segment": (106.9, 144.3),
        "figures": [{"t": 125.6, "caption": "Two ways to keep the wrong note out."},
                    {"t": 143.9, "caption": "The same idea in code."}],
        "body": [
            """<p><b>Hide the results first.</b> In the first call, the model saw the notes without “booked” or “not booked”. Now Sonnet kept the wrong
note for 7 guests, not for 46, and never lost the right one. In the paper, the same step brought back 33 of the 36 lost recommendations.</p>""",
            """<p><b>Give a clear rule.</b> “Which notes should we keep?” leaves open what counts. “Keep every note where the earlier guest asked
for the same price, the same area and the same kind of house” doesn't. With this rule, neither model kept a wrong note, whatever the results said.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Results are still useful.</b> If a guest left because the room was dirty, the assistant should know. So don't delete the results. Use
them in the second step, when you already know which cases are alike.</p>""",
            """<p><b>Limits.</b> We wrote the notes ourselves, and they are short. In real life, a rule is harder to write. We asked each question once, so
differences of two or three guests may be chance.</p>""",
            """<div class="box key"><b class="t">Key idea</b>First ask “is it the same kind of case?”, and only then “how did it end?”</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The best solution is to delete all old results from the memory.”",
             "answer": "False.", "why": "Results can matter for the decision. They should only stay out of the first step, when the notes are picked.", "key": {"value": False}},
            {"kind": "number", "q": "Hiding the results brought back 33 of the 36 lost recommendations in the paper. What percentage is that? (nearest whole percent)",
             "answer": "92%.", "why": "33 / 36 = 0.917.", "key": {"parts": [{"label": None, "value": 92, "tol": 0.5, "unit": "%"}]}},
        ],
    },
]
