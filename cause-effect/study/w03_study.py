"""Study guide content for Why? Cause and Effect, episode 3: When the Groups Disagree.

Build:  python framework/study_guide.py cause-effect w03
Our numbers: code/w03_groups_disagree (31 Dec 2026). Sources in its README.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 3",
    "title": "When the Groups Disagree",
    "tagline": "Better in every group, worse in total",
    "duration": "2:21",
    "intro": """<p>One treatment is better in every group, and worse in total. This is no mistake in the calculation. This episode shows how it happens, and why the same table can have two different right answers.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (a hidden third thing). Penguins: Horst, Hill and Gorman, palmerpenguins, CC0. Kidney stones: Charig et al., BMJ 1986, and Julious and Mullee, BMJ 1994.
This is history, not medical advice. The plants are made up. Code: <code>code/w03_groups_disagree</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "The total can turn around",
        "segment": (17.1, 38.5),
        "figures": [{"t": 26.0, "caption": "342 penguins together: the line goes down."},
                    {"t": 38.1, "caption": "Inside each species, it goes up."}],
        "body": [
            """<p><b>All birds together:</b> longer bills are less deep. The correlation is −0.24.</p>""",
            """<p><b>Inside each species:</b> longer bills are deeper. The correlations are +0.39, +0.65 and +0.64.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> The groups sit in different places. Gentoo penguins have long bills that aren't deep, and Adelie penguins have short, deep ones. The total line mostly follows the distance between the groups, not what happens
inside them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A total can point the other way than every one of its groups. This is Simpson's paradox.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a line goes up in all three groups, it must also go up for all together.”",
             "answer": "False.", "why": "The penguins show the opposite: up in each species, down in total.", "key": {"value": False}},
            {"kind": "mc", "q": "You want to know if a Gentoo with a longer bill also has a deeper one. Which number do you use?",
             "options": ["−0.24, from all birds", "+0.64, from the Gentoo penguins", "The average of all four numbers"],
             "answer": "B.", "why": "The question is about birds of one species, so look inside it.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Easy cases and hard cases",
        "segment": (38.5, 85.2),
        "figures": [{"t": 62.2, "caption": "1986: blue is ahead twice, and behind in total."},
                    {"t": 72.6, "caption": "Blue got the hard cases."}],
        "body": [
            """<p><b>The table of 1986.</b> Blue (open surgery) worked more often for small stones, 93% against 87%, and for large stones, 73% against 69%. In total, it's 78% against 83%.</p>""",
            """<p><b>The reason.</b> 263 of the 350 blue patients had large stones, the hard cases. In the orange group, it was only 80 of 350. So the total compares different patients.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The same mix.</b> If both treatments get the same mix of stones, blue has 83% and orange 78%. The size of the stones is a confounder, as the warm day in episode 2: it moves the choice of the treatment, and the success.</p>""",
            """<p><b>Honest limit.</b> With 700 patients, the difference between the treatments could still be chance: from −1 to +12 points.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Before you compare two totals, ask: did both get the same kind of cases?</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "The best hospital of a country has more deaths than a small one. What is a likely reason?",
             "options": ["Good doctors are dangerous", "It gets the hardest cases", "Small hospitals always lie"],
             "answer": "B.", "why": "As with the large stones: the total compares different patients.", "key": {"choice": 1}},
            {"kind": "number", "q": "A teacher has 10 easy pupils (90% pass) and 90 hard ones (50% pass). What percentage of all 100 passes?",
             "answer": "54%.", "why": "9 + 45 = 54 of 100.", "key": {"parts": [{"label": None, "value": 54, "tol": 0, "unit": "%"}]}},
        ],
    },
    {
        "title": "The same table, the opposite answer",
        "segment": (85.2, 133.0),
        "figures": [{"t": 100.2, "caption": "Every number is the same. Only the story is new."},
                    {"t": 122.4, "caption": "The test in both toy worlds."}],
        "body": [
            """<p><b>A new story.</b> Now blue and orange are two plant foods, and a coin decides which plant gets which. The groups are healthy and spotted leaves, one month later. All numbers stay the same.</p>""",
            """<p><b>The group is now a result.</b> Orange keeps 77% of the plants healthy, blue only 25%. That's how orange helps. If you compare only plants with equal leaves, you remove this help from the comparison.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The test.</b> We built both worlds. When everybody gets blue, and then everybody gets orange, blue wins with the stones, and orange wins with the plants.</p>""",
            """<p><b>The question to ask:</b> what came first? If the group was there before the treatment and decided about it, look inside the groups. If the treatment changed the group, look at the total. This is a good first question, but
not a complete rule. In the plant world, the total is also fair because a coin decided. That's the next episode.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The numbers can't tell you which answer is right. You need to know how they came about.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A coin decides who gets a sleeping pill. You split the people by how many hours they slept that night. Which comparison shows if the pill helps them to feel rested?",
             "options": ["The total", "Only people who slept equally long", "Only people who slept badly"],
             "answer": "A.", "why": "The hours of sleep are a result of the pill. With equal hours, its help is hidden.", "key": {"choice": 0}},
            {"kind": "tf", "q": "“A computer that sees only the table can always find out whether the groups or the total are right.”",
             "answer": "False.", "why": "Our two worlds make the same table, but the right answers are opposite.", "key": {"value": False}},
        ],
    },
]
