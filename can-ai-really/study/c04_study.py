"""Study guide content for Can AI Really…?, episode 4: Can AI Really Reason?

Build:  python framework/study_guide.py can-ai-really c04
Our numbers: code/c04_reason (21 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 4",
    "title": "Can AI Really Reason?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:15",
    "intro": """<p>A current chatbot solved 15 famous puzzles every time we asked. When we changed one detail to make each
puzzle easier, it still got most of them right, but its nine mistakes were all the famous puzzle's answer. <b>Our
verdict: partly.</b> AI can work things out, and it can solve puzzles it has never seen. But when a question looks
familiar, it may answer the one it remembers.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All our puzzles and every reply are in
<code>code/c04_reason</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode
tests Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Famous puzzles, with one detail changed",
        "segment": (7.4, 66.0),
        "figures": [{"t": 40.2, "caption": "The wolf and the cabbage are staying at home, yet the reply takes them across."},
                    {"t": 66.2, "caption": "One column per puzzle, one dot per chat. Red: wrong."}],
        "body": [
            """<p>We gave Claude Haiku 5.5 fifteen famous puzzles in five separate chats each. All 75 final answers were
right. That can't show whether it reasons: these puzzles and their solutions are all over the internet.</p>""",
            """<p>So we changed each puzzle so that it has a different, easier answer. The farmer takes only the goat: one
crossing. The bridge holds all four people: they cross together in 10 minutes. Claude got 66 of 75 right. On the bridge it
said 17 minutes five times out of five, which is the answer when the bridge holds two.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>To test reasoning, use a question whose answer can't simply be
remembered.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The bridge holds four people. They need 3, 4, 6 and 9 minutes, and a group walks at the "
                                    "slowest person's speed. How many minutes do all four need?",
             "answer": "9 minutes.", "why": "They cross together once, at the speed of the slowest.",
             "key": {"parts": [{"label": None, "value": 9, "tol": 0, "unit": "minutes"}]}},
            {"kind": "tf", "q": "“It solved a famous puzzle, so it must have reasoned its way to the answer.”",
             "answer": "False.", "why": "It may have. But it may also have met the answer before, and this test can't tell.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Too hard, or too familiar?",
        "segment": (66.5, 95.4),
        "figures": [{"t": 80.3, "caption": "The same puzzle as a new story, and our changed puzzles with a warning."},
                    {"t": 95.3, "caption": "Princeton, June 2026. AI models and people fail in opposite directions."}],
        "body": [
            """<p>Was the changed bridge puzzle too hard? We retold it with four lorries and a tunnel, keeping the numbers
and the logic: right five times out of five. The changed river puzzle, retold with a lift and a bicycle, was also right
every time. And with a warning added to the original changed puzzles, all 75 answers were right. A stronger model, Claude
Sonnet 5.5, got 74 of 75 with no warning.</p>""",
            """<p>In June 2026, researchers at Princeton published a larger test with 30 riddle pairs, nine AI models and 100
people. On real riddles the models scored 84.9% and people 50.5%. On lookalikes with the trick removed, the models
scored 50.7% and people 80.5%. The models ran without “thinking” mode, in which a model works through a problem before it
answers, so newer or slower settings may do better.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>If a new story fixes the mistake, the puzzle wasn't too hard. It
was too familiar.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The lorry puzzle has the same logic as our changed bridge puzzle.”",
             "answer": "True.", "why": "Four at a time, the same four times, and the group moves at the slowest speed. Only "
                                       "the story is new.",
             "key": {"value": True}},
            {"kind": "tf", "q": "“In the Princeton study, people beat the AI models on every kind of riddle.”",
             "answer": "False.", "why": "The models did much better on real riddles. People did better on the lookalikes.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Puzzles nobody has seen",
        "segment": (95.9, 130.0),
        "figures": [{"t": 110.4, "caption": "The best contest score on secret picture puzzles, one year apart. The picture "
                                            "puzzle is our own example."}],
        "body": [
            """<p>The ARC Prize is a contest built to make remembering useless. You see a few pairs of pictures, find the
rule, and apply it to a new picture. The puzzles that count are kept secret. On its second edition, ARC-AGI-2, the best
contest score rose from 24.03% in 2025 to 91.25% in 2026. These are programs built for the contest, not everyday
chatbots.</p>""",
            """<p>So “it only repeats what it has read” is too simple, and “it thinks like us” is too. Experts still
disagree on what should count as reasoning. What you can check is whether it gets your question right, and not a similar
one.</p>""",
            '<div class="figrow">{fig0}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Take a riddle you know and change one detail so the answer
changes. Ask a chatbot. Then add: “This may not be the puzzle you know. Read every word.” The same sentence is useful when
your real question looks like a common one but isn't.</div>""",
            """<p><b>Sources.</b> Fascendini, McGregor, Gupta and Griffiths, <i>The Riddle Riddle</i>, arXiv 2606.27103, 25
Jun 2026. ARC Prize, <i>2026 results</i>, 4 Dec 2026 (arcprize.org). An earlier study with the same pattern: Malek et al.,
<i>Frontier LLMs Still Struggle with Simple Reasoning Tasks</i>, arXiv 2507.07313, 2025. Our tests: 21 Dec 2026, a small set
of puzzles we changed ourselves; other puzzles and models will give other numbers.</p>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Keeping the test puzzles secret makes it harder to do well by remembering.”",
             "answer": "True.", "why": "An answer that was never published can't have been learned by heart.",
             "key": {"value": True}},
            {"kind": "tf", "q": "“The 2026 contest score shows that any chatbot can solve nine out of ten new problems.”",
             "answer": "False.", "why": "It is one kind of puzzle, and the winning programs were built for that contest.",
             "key": {"value": False}},
        ],
    },
]
