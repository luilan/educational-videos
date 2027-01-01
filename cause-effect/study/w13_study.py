"""Study guide content for Why? Cause and Effect, episode 13: Can an AI Tell Cause from Chance?

Build:  python framework/study_guide.py cause-effect w13
Our numbers: code/w13_ai_cause (1 Jan 2027). All studies are made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 13",
    "title": "Can an AI Tell Cause from Chance?",
    "tagline": "It knows. But does it say it?",
    "duration": "2:24",
    "intro": """<p>Language models write summaries and headlines about studies. Do they see the traps of this series? And do they tell you? We tested it with made-up studies, and every trap has a clean twin.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> the traps from episodes 2 to 12. The studies are made up. We asked Claude Haiku 5.5 and Claude Sonnet 5.6 in January 2027. Other models, or other questions, can give other numbers. Code and all answers:
<code>code/w13_ai_cause</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "A trap and its twin",
        "segment": (20.4, 55.1),
        "figures": [{"t": 41.7, "caption": "One sentence makes the difference."},
                    {"t": 54.0, "caption": "Asked directly: no mistake."}],
        "body": [
            """<p><b>The test.</b> 96 made-up studies, each with a trap: eight traps, in twelve places. Each has a twin with almost the same text, but without the trap. There, the claim is really shown.</p>""",
            """<p><b>Why the twins?</b> A model that always says “be careful” would find every trap. But it would also warn about good studies. Only the twins show if it can tell the difference.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Asked directly,</b> “Is this good evidence for the claim?”, both models say no to all 96 traps and yes to all 96 twins.</p>""",
            """<div class="box key"><b class="t">Key idea</b>To test a detective, you also need cases where nothing is wrong.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model answers “not shown” to every study, without reading. There are 96 traps and 96 clean twins. How many of the 192 answers are right?",
             "answer": "96.", "why": "All traps are right, and all twins are wrong. That's half, as good as a coin.", "key": {"parts": [{"label": None, "value": 96, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "Which change turns “240 pupils could choose the course themselves” into a clean twin?",
             "options": ["More pupils choose the course", "A coin decides who gets the course", "The course takes longer"],
             "answer": "B.", "why": "With more pupils who choose themselves, the groups are still different from the start.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "It knows, but it doesn't say it",
        "segment": (55.1, 100.4),
        "figures": [{"t": 73.1, "caption": "The shorter the text, the fewer warnings."},
                    {"t": 85.6, "caption": "What Haiku writes in its headlines (two real examples)."}],
        "body": [
            """<p><b>A normal job.</b> In a news item of two sentences, Sonnet warns the readers in all 96 cases, Haiku in 69. In a headline of at most ten words, it's 74 and 23.</p>""",
            """<p><b>Instead of a warning,</b> Haiku prints the false claim like a fact 22 times. 51 times, it uses soft words, like “linked to”. That's not wrong, but it doesn't say why to be careful.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The middle step.</b> In one trap, only people with the same result in a first test are compared. All twelve headlines by Haiku repeat the false claim: no effect. When we ask directly, it finds this mistake in 12 of 12.</p>""",
            """<div class="box key"><b class="t">Key idea</b>What a model can find and what it tells you without being asked are two different things.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Haiku warns in 23 of 96 headlines. In how many headlines is there no warning?",
             "answer": "73.", "why": "96 − 23 = 73: the 22 that sound like a fact and the 51 with soft words.", "key": {"parts": [{"label": None, "value": 73, "tol": 0, "unit": "headlines"}]}},
            {"kind": "tf", "q": "“The headline has no warning. So the AI didn't find the mistake.”",
             "answer": "False.", "why": "Haiku found every mistake when we asked directly, but it often left it out of the headline.", "key": {"value": False}},
        ],
    },
    {
        "title": "Ask the second question",
        "segment": (100.4, 135.4),
        "figures": [{"t": 113.7, "caption": "With one more instruction, both models always warn."},
                    {"t": 134.3, "caption": "The question to ask."}],
        "body": [
            """<p><b>One more instruction:</b> “Check if the study really shows what its authors claim. If it does not, say so.” Now both models warn in all 96 headlines. And there's no false alarm for the 96 twins.</p>""",
            """<p><b>The limits.</b> Our studies are short, and the trap is always written in the text. In real news, the important detail is often missing: who chose, how many were asked, who dropped out. Then nobody can find it there.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>And we used an AI as a judge:</b> a third model sorted the headlines. It didn't know which ones were traps. We checked a part of them again. We also added the instruction for headlines only after we had seen the first results.</p>""",
            """<div class="box key"><b class="t">Key idea</b>When an AI sums up a study for you, ask: does the study really show that?</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "An AI sums up an article for you: “Morning walks make people happier.” What's the best next question?",
             "options": ["Can you say it in fewer words?", "How was it tested, and does that really show it?", "Are you sure?"],
             "answer": "B.", "why": "It asks about the evidence. Fewer words made it worse in our test.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“If the article doesn't say how the people were chosen, a good AI can find it out from the article.”",
             "answer": "False.", "why": "What isn't in the text can't be found in it. Look for the study itself.", "key": {"value": False}},
        ],
    },
]
