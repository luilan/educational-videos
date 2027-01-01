"""Study guide content for Why? Cause and Effect, episode 8: Back to Normal.

Build:  python framework/study_guide.py cause-effect w08
Our numbers: code/w08_back_to_normal (1 Jan 2027). People and shops are made up; bikes: UCI 275, CC BY 4.0.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 8",
    "title": "Back to Normal",
    "tagline": "After the worst day comes a better one",
    "duration": "2:10",
    "intro": """<p>We often start something new at the worst moment: a tea, a coach, a new plan. Then things get better. This episode shows why they usually get better anyway, and how a coin tells the difference.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (why a coin decides). The people and the shops are made up. The bikes are real: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0. Code:
<code>code/w08_back_to_normal</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Bad luck doesn't stay",
        "segment": (15.4, 56.8),
        "figures": [{"t": 45.8, "caption": "A useless tea, and 91% feel better."},
                    {"t": 56.4, "caption": "Why a very bad day is usually followed by a better one."}],
        "body": [
            """<p><b>The world.</b> Everybody has a usual level, and good and bad days around it. We pick people on a very bad day. Their average is 34 points.</p>""",
            """<p><b>One week later,</b> they're at 50, and 91% feel better. They all drank our tea, but the tea does nothing.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> We picked people because today is very bad. That's usually a low level and bad luck together. A week later, the low level is still there, but the luck is new. So they go back to their own usual level, which is 50 here.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If you pick the worst moment, the next one is probably better. This is called regression to the mean.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You throw two dice and get 2, the worst result. You blow on the dice and throw again. What will probably happen?",
             "options": ["A better result, because of the blowing", "A better result, with or without the blowing", "Again 2"],
             "answer": "B.", "why": "Almost every other result is better than 2. The blowing does nothing.", "key": {"choice": 1}},
            {"kind": "number", "q": "A person's usual level is 55. Today is a very bad day with 30 points. How many points do you expect a week from now?",
             "answer": "55.", "why": "The luck is new, so the best guess is the usual level.", "key": {"parts": [{"label": None, "value": 55, "tol": 0, "unit": "points"}]}},
        ],
    },
    {
        "title": "Down from the top, too",
        "segment": (56.8, 93.6),
        "figures": [{"t": 69.1, "caption": "The worst get better, and the best get worse."},
                    {"t": 83.9, "caption": "Real bikes: a week later, almost normal."}],
        "body": [
            """<p><b>Both directions.</b> In our town, the worst 20 shops get a coach, and the best 20 get a prize. A year later, the worst are better on average, and the best are worse. You could think that coaches help and prizes make people lazy. But neither did
anything.</p>""",
            """<p><b>Real bikes.</b> On the worst day of a month, 2,026 bikes were rented on average, and one week later 4,366. On the best day, it was 6,011, and one week later 4,805. An average day has 4,523. So a week later, it's almost a normal day again.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>How far?</b> It depends on the share of luck. If a result is only skill, nothing comes back. If it's half luck, the extreme ones come half of the way back to the average. If it's only luck, they come all the way.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The more luck is in a result, the less a record says about the next time.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A player has the best season of all, gets on the cover of a magazine, and plays a bit worse the next year. What's the simplest explanation?",
             "options": ["The magazine brings bad luck", "The best season also needed good luck", "The player became lazy"],
             "answer": "B.", "why": "Good luck was a part of the record, and it doesn't come back every year.", "key": {"choice": 1}},
            {"kind": "number", "q": "The average shop sells 100, and results are half luck. The worst shops sold 60 this year. What do you expect on average next year?",
             "answer": "80.", "why": "They come half of the way back: from 60 to 80.", "key": {"parts": [{"label": None, "value": 80, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Compare with “without”",
        "segment": (93.6, 122.7),
        "figures": [{"t": 115.8, "caption": "Only the comparison shows what the tea does."},
                    {"t": 122.3, "caption": "The question to ask."}],
        "body": [
            """<p><b>The coin again.</b> Everybody has a very bad day, but only half of them get the tea. With tea: 16 points better. Without tea: also 16 points better. So the tea brings nothing.</p>""",
            """<p><b>A tea that works.</b> In another world, the tea really brings 5 points. Then it's 21 with tea, and 16 without. “Before and after” says 21. The comparison says 5, and that's the truth.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>In real life,</b> this trap is everywhere: a speed camera at the corner with the most accidents last year, extra lessons after the worst test, a new trainer after five lost games. Some of these things really help. But before and after
alone can't show it.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Don't ask only if it got better. Ask if it got better than without it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A coin decides who gets extra lessons after a bad test. With lessons: 12 points better. Without: 9 points better. How many points do the lessons bring?",
             "answer": "3.", "why": "12 − 9 = 3. The other 9 come anyway.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "points"}]}},
            {"kind": "tf", "q": "“After a speed camera was put at the worst corner, there were fewer accidents. So the camera works.”",
             "answer": "False.", "why": "It may work, but this doesn't show it. The worst corner of a year probably also had bad luck.", "key": {"value": False}},
        ],
    },
]
