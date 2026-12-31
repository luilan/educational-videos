"""Study guide content for The Frontier, episode 30: Undo Just One Thing.

Build:  python framework/study_guide.py frontier x30
Paper numbers: arXiv 2612.48887 (30 Dec 2026), introduction and Table 1. Our numbers: code/x30_undo (31 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 30",
    "title": "Undo Just One Thing",
    "tagline": "What must an agent write down?",
    "duration": "2:34",
    "intro": """<p>An assistant changes a sheet five times. Then you want to take back the first change, and keep the others. If the assistant has only the old and new numbers, this is often impossible to do right. In our test, the smaller
model didn't notice the problem. One more sentence about its log solved almost everything.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 12 (notes that the agent manages) of this series helps. Code and all logs and answers: <code>code/x30_undo</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Same number, two meanings",
        "segment": (7.5, 50.9),
        "figures": [{"t": 30.2, "caption": "The sheet can't tell you which one it was."},
                    {"t": 50.0, "caption": "Try every meaning, and compare the ends."}],
        "body": [
            """<p><b>The problem.</b> A room has 100 seats, then 120, then 130. If the last request was “set it to 130”, then it stays 130 without the first change. If it was “add ten seats”, it becomes 110. The numbers in the sheet are the
same in both cases. No model can find out the difference from them.</p>""",
            """<p><b>The paper.</b> Huang and others (arXiv 2612.48887, 30 December 2026, a preprint) let the agent keep every meaning that fits. When somebody takes back a change, it plays the later changes again with each meaning. If all
of them end in the same sheet, the repair is safe. If not, it leaves the case open.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result.</b> This repaired 19 of 32 test cases exactly. When each later change needed one single meaning, only 5. Often several meanings lead to the same end, and then you don't need to know which one was right.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A sheet shows what changed. It doesn't show what was meant.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A budget is 200, then 250, then 500. The last request was: “Double it.” We take back the change from 200 to 250. What is the budget now?",
             "answer": "400.", "why": "The request is played again on the old value: 200 × 2 = 400.", "key": {"parts": [{"label": None, "value": 400, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Two meanings fit a change. Played again, both end in the same sheet. What should the agent do?",
             "options": ["Ask which meaning is right", "Repair the sheet", "Refuse"],
             "answer": "B.", "why": "The result is the same with both meanings, so the question isn't needed.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Only the numbers",
        "segment": (50.9, 92.9),
        "figures": [{"t": 82.3, "caption": "Haiku leaves the old numbers, and gives a reason that isn't true."},
                    {"t": 92.0, "caption": "Sonnet asks, nearly every time."}],
        "body": [
            """<p><b>Our test.</b> 64 made-up events with guests, chairs, meals, bottles and music. The number of guests goes up. Later numbers are either made from the guests or fixed. Then we take back the change of the guests. The model
sees old and new numbers, and may write ASK for a cell.</p>""",
            """<p><b>Haiku,</b> the smaller model, asked about 2 of the 192 unclear numbers. It left almost all numbers as they were, and 55 of 64 sheets had a wrong number.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Sonnet,</b> the bigger model, asked about 185 numbers, and only 2 sheets were wrong. That's honest, but it means about three questions for every event. And maybe the person who knows the answer is gone.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If something can't be known from the notes, the right answer is a question. But better notes save the question.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "The sheet says: guests 140 → 180, meals 40 → 180. Do the meals depend on the guests?",
             "options": ["Yes, the numbers are equal", "No, the sheet has no formula", "You can't know it from this"],
             "answer": "C.", "why": "It could be “one meal for each guest” or “180 meals, the kitchen can't make more”. Both give 180.", "key": {"choice": 2}},
            {"kind": "number", "q": "Sonnet asked about 185 numbers in 64 events. How many questions is that for each event? (one decimal)",
             "answer": "2.9.", "why": "185 / 64 = 2.89.", "key": {"parts": [{"label": None, "value": 2.9, "tol": 0.05, "unit": None}]}},
        ],
    },
    {
        "title": "What to write down",
        "segment": (92.9, 144.5),
        "figures": [{"t": 123.2, "caption": "Better notes, fewer wrong sheets."},
                    {"t": 137.2, "caption": "Our own unclear sentence."}],
        "body": [
            """<p><b>Its own log.</b> Now the model writes a short log while it works, and later has only this log. With Haiku's logs, 30 sheets were wrong. Half of the logs had lines with numbers only. With Sonnet's logs, none was
wrong.</p>""",
            """<p><b>One rule.</b> We told it: write down where each number comes from, fixed or made from another cell. Now Haiku had 2 wrong sheets, and Sonnet none. With the user's own words, both had none.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Words can be unclear, too.</b> At first we wrote: “The kitchen can make 180 meals. Order that many, please.” Haiku often read it as “one for each guest”, and 17 sheets were wrong with the rule. This was our mistake. We
wrote a clearer sentence and ran the test again. In real life, the best moment for a question is right when the change is made.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Save the request and the reason, not only the result. Then a change can be played again on another start.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which log line is best for a later undo?",
             "options": ["chairs: 30 → 215", "chairs changed as the user asked", "chairs: 215, made from guests (guests + 5)"],
             "answer": "C.", "why": "Only this line says how to make the number again when the guests change.", "key": {"choice": 2}},
            {"kind": "tf", "q": "“If the agent keeps the user's exact words, there can be no mistake.”",
             "answer": "False.", "why": "Words can have two meanings, like our “order that many”. Then only a question helps.", "key": {"value": False}},
        ],
    },
]
