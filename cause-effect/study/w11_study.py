"""Study guide content for Why? Cause and Effect, episode 11: Nature Flips the Coin.

Build:  python framework/study_guide.py cause-effect w11
Numbers: John Snow 1855 and 1856 (public domain), our calculations in code/w11_nature_coin (1 Jan 2027).
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 11",
    "title": "Nature Flips the Coin",
    "tagline": "London, 1854: an experiment that nobody planned",
    "duration": "2:41",
    "intro": """<p>Sometimes a coin is impossible: nobody may give half of a city dirty water. But sometimes, luck or an old decision has already divided people. This episode shows a famous case, with the original numbers, and a toy town where the same idea fails.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (why a coin decides) and episode 2 (the hidden third). The London numbers are from John Snow's publications of 1855 and 1856. Blue is the Lambeth Company, orange the Southwark and Vauxhall Company. The toy town is made up. Code:
<code>code/w11_nature_coin</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "An experiment that nobody planned",
        "segment": (21.9, 62.7),
        "figures": [{"t": 35.2, "caption": "In 1852, one company moved above the sewage."},
                    {"t": 49.0, "caption": "Two pipes in the same street (a drawing, not a map)."}],
        "body": [
            """<p><b>Two companies</b> sold water from the river Thames in the south of London. In 1852, blue moved up the river, above the sewage. Orange stayed in the middle of the city.</p>""",
            """<p><b>The luck:</b> the pipes of both ran through the same streets. Neighbors often had different water, and most people didn't know which. Snow counts about 300,000 people in these two groups.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The work:</b> for every death, Snow (with a helper in some areas) had to find out which water the house had. If nobody knew, he tested it for salt: the orange water had 38 grains per gallon, the blue one 1.</p>""",
            """<div class="box key"><b class="t">Key idea</b>In a natural experiment, nobody plans the groups. They were divided by something that has nothing to do with the result.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Which of these is most like a natural experiment about the effect of a longer school year?",
             "options": ["Ambitious families move to towns with a longer school year", "A state changes the date of the school year for everybody born after a certain day", "Good schools decide to teach longer"],
             "answer": "B.", "why": "Nobody chooses the birthday to get a longer school year. In A and C, the groups were probably different before.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“A natural experiment needs somebody who flips a coin.”",
             "answer": "False.", "why": "Nobody flips a coin. Something else divides the groups, and it should be as good as a coin.", "key": {"value": False}},
        ],
    },
    {
        "title": "Compare in the same places",
        "segment": (62.7, 100.8),
        "figures": [{"t": 72.3, "caption": "All houses of both companies."},
                    {"t": 89.9, "caption": "The 15 areas where both had many customers."}],
        "body": [
            """<p><b>All houses:</b> 315 deaths per 10,000 houses with orange water, 37 with blue. That's more than eight times as many.</p>""",
            """<p><b>A weak point:</b> some areas only had orange water. Maybe these areas were worse for other reasons. So we compare only the 15 areas where both companies had at least 1,000 people.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The result stays:</b> orange is higher in all 15 areas, together about six times. If the water didn't matter, that would be like 15 heads in a row: once in about 33,000 tries.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Compare neighbors with neighbors. Then the area can't be the reason for the difference.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A company supplies 20,000 houses, and there are 60 deaths. How many deaths is that per 10,000 houses?",
             "answer": "30.", "why": "60 / 20,000 × 10,000 = 30.", "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": "deaths"}]}},
            {"kind": "number", "q": "If the water didn't matter, orange would be higher in an area with a chance of one half. How often would it be higher in all of 5 areas? Once in … tries.",
             "answer": "32.", "why": "2 × 2 × 2 × 2 × 2 = 32.", "key": {"parts": [{"label": None, "value": 32, "tol": 0, "unit": "tries"}]}},
        ],
    },
    {
        "title": "Is nature's coin fair?",
        "segment": (100.8, 153.2),
        "figures": [{"t": 125.2, "caption": "A toy town where the water does nothing, and the families choose."},
                    {"t": 152.1, "caption": "Three questions for every natural experiment."}],
        "body": [
            """<p><b>A toy town.</b> The water does nothing. But with blue water, 26 of 1,000 people are sick, and with orange water 50. Why? The families chose the company themselves, and the homes with orange water are more crowded.</p>""",
            """<p><b>Look at the time before:</b> 1.8 people per room with blue, 2.2 with orange. The groups weren't alike. In equally crowded homes, it's 38 and 38.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>And London?</b> The owners chose, too, but years earlier, when both waters were dirty. Snow wrote that there was no difference between the people or the houses. That's a good argument, but he gave no table for it.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Ask: Who decided? Did it have to do with the result? Were both groups alike before?</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You compare people who live left and right of a river. Only on the left is there a new park. What should you check first?",
             "options": ["Whether both sides were alike before the park", "Whether the park is beautiful", "Whether the river is deep"],
             "answer": "A.", "why": "If the left side was richer or younger before, the difference may have nothing to do with the park.", "key": {"choice": 0}},
            {"kind": "tf", "q": "“Nobody planned the groups. So the comparison is always fair.”",
             "answer": "False.", "why": "In the toy town, nobody planned the groups either, and the comparison was wrong.", "key": {"value": False}},
        ],
    },
]
