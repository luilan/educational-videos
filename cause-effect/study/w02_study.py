"""Study guide content for Why? Cause and Effect, episode 2: The Hidden Third.

Build:  python framework/study_guide.py cause-effect w02
Our numbers: code/w02_hidden_third (31 Dec 2026). The town is made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 2",
    "title": "The Hidden Third",
    "tagline": "Ice cream doesn't fill the pool",
    "duration": "2:13",
    "intro": """<p>Two things can really move together, again and again, and still neither one causes the other. Something else moves both. This episode shows how to remove such a hidden third thing, and when that fails.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1 helps (what a correlation is, and how chance fools us). All towns in this episode are made up, so we know the truth. Code:
<code>code/w02_hidden_third</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "A link without an arrow",
        "segment": (7.5, 59.6),
        "figures": [{"t": 34.1, "caption": "120 summer days in our town."},
                    {"t": 59.2, "caption": "The truth: the warm day moves both."}],
        "body": [
            """<p><b>The link is real.</b> On days with more ice cream, there are more swimmers. The correlation is 0.74. A hundred more ice creams come with 54 more swimmers. This isn't chance: it happens every summer.</p>""",
            """<p><b>The plan fails.</b> We give away 200 free ice creams every day and replay the same summer. Before: 419 swimmers a day. After: 419.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> A warm day sells ice cream, and a warm day fills the pool. If we change the ice cream, the weather stays the same, and so does the pool. A third thing that moves both is called a <b>confounder</b>.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“Comes with” isn't “brings”. A link can help you guess, and still be useless as a plan.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Children with bigger shoes read better. What is the best explanation?",
             "options": ["Big shoes help with reading", "Reading makes feet grow", "Age moves both"],
             "answer": "C.", "why": "Older children have bigger feet and have had more time to learn to read.", "key": {"choice": 2}},
            {"kind": "tf", "q": "“You can't see the thermometer, but many ice creams were sold today. So the pool is probably full.” Is this a reasonable guess in our town?",
             "answer": "True.", "why": "The link is fine for guessing. It only fails when you change the ice cream yourself.", "key": {"value": True}},
        ],
    },
    {
        "title": "Compare days that are alike",
        "segment": (59.6, 94.1),
        "figures": [{"t": 72.9, "caption": "Every group of 2 °C on the same center: the direction is gone."},
                    {"t": 93.7, "caption": "A real effect survives the repair."}],
        "body": [
            """<p><b>Groups.</b> If two days have the same temperature, then the temperature can't explain a difference between them. So we compare days only with days from the same group, 2 °C wide. The correlation falls from 0.74 to 0.05.</p>""",
            """<p><b>One more column.</b> We can also give the temperature to the straight line, next to the ice cream. This is called “holding the temperature equal”. The 54 extra swimmers typically become 0.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>It doesn't delete everything.</b> In a second town, 100 ice creams really bring 20 swimmers. The simple line says 74: the true 20, plus 54 from the weather. With the temperature, it says 20.</p>""",
            """<p>These are typical values of 2,000 summers. A single summer is less exact: in the second town, it says anything from about 6 to 34.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Hold the third thing equal. What is left can't come from it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In another town, the simple line says 90 swimmers. The weather alone makes 54 of them. How many are left for the ice cream?",
             "answer": "36.", "why": "90 − 54 = 36.", "key": {"parts": [{"label": None, "value": 36, "tol": 0, "unit": "swimmers"}]}},
            {"kind": "mc", "q": "You want to know if the shoe size matters for reading. Which comparison is best?",
             "options": ["All children of a school", "Only children who are eight years old", "Only children with big shoes"],
             "answer": "B.", "why": "Then age is held equal, and it can't explain the difference any more.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Two limits",
        "segment": (94.1, 129.4),
        "figures": [{"t": 104.4, "caption": "A bad thermometer removes only half."},
                    {"t": 116.1, "caption": "What nobody wrote down stays."}],
        "body": [
            """<p><b>Badly measured.</b> If the thermometer is typically wrong by 2 °C, then days that look alike aren't really alike. 25 of the 54 false swimmers stay.</p>""",
            """<p><b>Not in the table.</b> In a third town, school holidays also sell ice cream and fill the pool. We hold the temperature equal, and 50 false swimmers stay. With the holidays in the table, it's 0 again. But the table doesn't tell you
that a column is missing. You have to think of it.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>In the news,</b> you often read: “We took age and income into account.” That's good. But it says nothing about the things that nobody measured.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Always ask: what could move both? And did they measure it well?</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“They held age, income and weather equal. So the rest must be a real effect.”",
             "answer": "False.", "why": "A fourth thing could still move both. In our third town, it was the school holidays.", "key": {"value": False}},
            {"kind": "mc", "q": "A study asks people how much sport they do, and holds this answer equal. Many people don't remember it well. What happens?",
             "options": ["The influence of sport is completely removed", "A part of the influence of sport stays", "The study becomes an experiment"],
             "answer": "B.", "why": "It's like the bad thermometer: badly measured is only partly removed.", "key": {"choice": 1}},
        ],
    },
]
