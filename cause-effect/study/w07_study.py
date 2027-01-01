"""Study guide content for Why? Cause and Effect, episode 7: The Best of Twenty.

Build:  python framework/study_guide.py cause-effect w07
Our numbers: code/w07_best_of_twenty (1 Jan 2027). The lab and the teas are made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 7",
    "title": "The Best of Twenty",
    "tagline": "Ask many questions, and one answer gets lucky",
    "duration": "2:01",
    "intro": """<p>A fair experiment finds that a tea improves your memory. But it was one of twenty teas, and the headline doesn't say so. This episode shows why the best of many is often only lucky, and two ways to repair it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 5 and 6 (what a find is, and why many looks are dangerous). The lab and its teas are made up. Code: <code>code/w07_best_of_twenty</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Twenty tries for chance",
        "segment": (18.0, 57.4),
        "figures": [{"t": 38.6, "caption": "Our first ten labs. Five of them find a tea."},
                    {"t": 57.0, "caption": "More questions, more false finds."}],
        "body": [
            """<p><b>The lab.</b> Twenty teas, and each gets its own fair experiment with 200 people and a coin. None of the teas does anything.</p>""",
            """<p><b>The result.</b> For one tea, chance makes a false find in 5% of the experiments. For twenty teas, 65% of the labs have at least one. With a hundred teas, it's 99%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why so many?</b> Each tea stays quiet with a chance of 95%. But all twenty have to stay quiet: 0.95 × 0.95 × … twenty times, and that's only 36%. In the other 64%, at least one is loud. (Our simulation gives 65%.)</p>""",
            """<div class="box key"><b class="t">Key idea</b>With twenty questions, one false find is normal. It's no surprise, so it's no proof.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A lab tests 60 useless teas. How many false finds do you expect on average?",
             "answer": "3.", "why": "5% of 60 = 3.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "finds"}]}},
            {"kind": "tf", "q": "“The experiment with the ginger tea was fair, so it doesn't matter how many other teas they tested.”",
             "answer": "False.", "why": "Each test was fair. But picking the best of twenty gives chance twenty tries.", "key": {"value": False}},
        ],
    },
    {
        "title": "One tea, many slices",
        "segment": (57.4, 70.7),
        "figures": [{"t": 65.0, "caption": "The same people, sliced in a new way."},
                    {"t": 70.3, "caption": "Twenty groups: 43% find something."}],
        "body": [
            """<p><b>One question can hide many.</b> We test a single useless tea. In all 200 people together, it does nothing. So we look only at women, only at left-handed people, only at people born in May, and so on.</p>""",
            """<p><b>The result.</b> With twenty such groups, 43% of the labs find something. It's a bit less than with twenty teas because the groups share many people.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>How to notice it.</b> Be careful with headlines such as “helps women over 50” or “works on Mondays”. Did they plan this question before the experiment, or find it afterwards?</p>""",
            """<div class="box key"><b class="t">Key idea</b>Every group of people is a new question. Count them, too.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "“The pill didn't work in general, but it worked for men with blue eyes.” What's the best reaction?",
             "options": ["Great news for men with blue eyes", "Probably luck: how many groups did they look at?", "Blue eyes change the pill"],
             "answer": "B.", "why": "If you look at enough groups, one of them shines by chance.", "key": {"choice": 1}},
            {"kind": "number", "q": "A team looks at 4 age groups, for men and women separately. How many questions is that?",
             "answer": "8.", "why": "4 × 2 = 8 groups, and each one is a new try for chance.", "key": {"parts": [{"label": None, "value": 8, "tol": 0, "unit": "questions"}]}},
        ],
    },
    {
        "title": "Be stricter, or test again",
        "segment": (70.7, 111.9),
        "figures": [{"t": 88.7, "caption": "Our five winners, tested again with new people."},
                    {"t": 105.2, "caption": "One tea really works: who finds it?"}],
        "body": [
            """<p><b>Repair 1: a stricter limit.</b> Share the 5% between all questions. With twenty questions, each gets 0.25%. Then all twenty together are back at 5%. This is called the Bonferroni correction.</p>""",
            """<p><b>Repair 2: test the winner again.</b> New people don't know about the old luck. Only two or three of a hundred false winners pass again.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>And real effects?</b> If one tea brings five more words, the stricter limit finds it in 70% of the labs. Testing every find again finds it in 89%. But it isn't free: it needs about 200 new people for each find.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The first test finds candidates. A second test, with new people, shows which ones are real.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "You test 10 teas and want 5% false finds for all of them together. Which limit, in percent, does each tea get?",
             "answer": "0.5%.", "why": "5% / 10 = 0.5%.", "key": {"parts": [{"label": None, "value": 0.5, "tol": 0, "unit": "%"}]}},
            {"kind": "mc", "q": "Your best tea has a great result. What is a fair second test?",
             "options": ["Count the same people again", "New people, and only this tea", "New people, and twenty other teas"],
             "answer": "B.", "why": "The same people bring the same luck. And new teas would be new tries.", "key": {"choice": 1}},
        ],
    },
]
