"""Study guide content for Why? Cause and Effect, episode 12: Before and After, With a Twin.

Build:  python framework/study_guide.py cause-effect w12
Numbers: toy towns in code/w12_twin; London: John Snow 1855 and 1856 (public domain). 1 Jan 2027.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 12",
    "title": "Before and After, With a Twin",
    "tagline": "Everything changes. Did this change more?",
    "duration": "2:38",
    "intro": """<p>“Before and after” is a very common proof, but a weak one: other things change at the same time. This episode adds a twin, a neighbor where nothing was done, and shows when that works and when it fails.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 8 (why things get better anyway) and episode 11 (London 1854). The library towns are made up. The London deaths are from John Snow's book of 1855. Code:
<code>code/w12_twin</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "The change minus the change",
        "segment": (17.9, 71.9),
        "figures": [{"t": 56.4, "caption": "Blue grew by 52, but orange also grew by 40."},
                    {"t": 70.8, "caption": "On average, only the twin finds the truth."}],
        "body": [
            """<p><b>Before and after:</b> the blue library opens on Sundays, and has 52 visitors a day more. But the number was going up already.</p>""",
            """<p><b>Side by side:</b> after the start, blue has 72 visitors more than orange. But blue always had more.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Both together:</b> orange changed nothing and grew by 40. That's what happens without Sundays. 52 − 40 = 12 visitors are left for the Sundays.</p>""",
            """<p><b>The truth</b> in our world is 15. One pair of towns is never exact. But the average of 2,000 worlds is 52 for before and after, 75 for side by side, and 15 with the twin.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Take the change of the one, and subtract the change of the twin. This is called difference in differences.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A shop gets a new sign. Its sales go from 200 to 260. The twin shop without a new sign goes from 150 to 190. How much did the sign bring?",
             "answer": "20.", "why": "The shop: +60. The twin: +40. 60 − 40 = 20.", "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "A town gets more bike lanes. Accidents go from 50 to 45. In the twin town, they go from 80 to 70. By how many did the bike lanes change the accidents? (Use a minus sign if they went down.)",
             "answer": "+5.", "why": "The town: −5. The twin: −10. −5 − (−10) = +5. There were fewer accidents, but the twin improved more.", "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": "accidents"}]}},
        ],
    },
    {
        "title": "Are they really twins?",
        "segment": (71.9, 106.8),
        "figures": [{"t": 92.9, "caption": "The method says 15, but the truth is 0."},
                    {"t": 105.7, "caption": "The check: does the gap already grow before?"}],
        "body": [
            """<p><b>The assumption.</b> Without the Sundays, blue would have changed like orange. Nobody can see that, because it didn't happen.</p>""",
            """<p><b>False twins.</b> In our second world, the Sundays do nothing. But blue has always grown faster. So the method finds 15 visitors that have nothing to do with the Sundays.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The check.</b> Look at the gap in the years before. For real twins, it stays about the same. If it already grows, the twin is no good. This finds 82% of our false twins. It also can't see what else happens to only one town later.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Twins don't have to be equally large. But they have to move together before the change.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You need a twin for a town with 300, 310, 320 visitors in the years before. Which one is best?",
             "options": ["300, 330, 360", "100, 110, 120", "320, 310, 300"],
             "answer": "B.", "why": "It's smaller, but it moves together with the town: +10 every year. The gap stays at 200.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“The gap was constant for eight years before. So the result with the twin is certainly right.”",
             "answer": "False.", "why": "Something else can come to only one of the towns at the same time. And the check misses some false twins.", "key": {"value": False}},
        ],
    },
    {
        "title": "London, before and after",
        "segment": (106.8, 147.4),
        "figures": [{"t": 133.2, "caption": "The dashed line: what we'd expect from the twin."},
                    {"t": 146.2, "caption": "More blue water, fewer deaths."}],
        "body": [
            """<p><b>1849:</b> both water companies have dirty water. <b>1854:</b> only orange does. In the 12 areas with almost only orange water, cholera deaths went from 2,261 to 2,458. In the 16 areas with both, from 3,905 to 2,547.</p>""",
            """<p><b>With the twin:</b> if the mixed areas had also changed by +9%, there would have been about 4,200 deaths. There were 40% fewer.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The dose:</b> the more people in an area had blue water, the more the deaths went down. That's what we'd expect if the water is the cause.</p>""",
            """<p><b>The limit:</b> Snow's table has only one epidemic before the change. So we can't check if the areas moved together before.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The argument gets stronger if more of the cause goes with more of the effect.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In the twin areas, cases go from 100 to 150. In the other areas, there were 200 cases before. How many do you expect there, if they change by the same percentage?",
             "answer": "300.", "why": "The twin has 50% more. 200 + 50% = 300.", "key": {"parts": [{"label": None, "value": 300, "tol": 0, "unit": "cases"}]}},
            {"kind": "mc", "q": "Which extra result would make the water argument in London weaker?",
             "options": ["Areas with more blue water also had fewer deaths in 1849 than in the epidemic before", "Areas with more blue water had a larger drop", "The drop was seen in most of the mixed areas"],
             "answer": "A.", "why": "Then these areas were already getting better before the water changed: false twins.", "key": {"choice": 0}},
        ],
    },
]
