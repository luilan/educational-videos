"""Study guide content for Why? Cause and Effect, episode 5: How Many People?

Build:  python framework/study_guide.py cause-effect w05
Our numbers: code/w05_how_many (31 Dec 2026). The school is made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 5",
    "title": "How Many People?",
    "tagline": "Small studies miss the truth, or exaggerate it",
    "duration": "2:07",
    "intro": """<p>A coin makes a study fair. But a fair study can still be too small. Then it usually misses a real effect, and if it finds one, the number is much too big. This episode shows both, and how to plan better.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 4 (why a coin decides). The school is made up: the learning app brings exactly 3 points, and the scores are typically 10 points away from the average. Code:
<code>code/w05_how_many</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Nothing found isn't nothing there",
        "segment": (16.7, 62.9),
        "figures": [{"t": 49.4, "caption": "Twenty studies of the same app. Two of them find something."},
                    {"t": 62.5, "caption": "With 40 pupils, most studies miss the effect."}],
        "body": [
            """<p><b>Every study is a bit lucky or unlucky.</b> The app always brings 3 points. But with 40 pupils, our first twenty studies say everything from −3 to +9.</p>""",
            """<p><b>What is a find?</b> Chance alone also makes differences. So a result only counts as a find if chance makes such a big difference in fewer than 5 of 100 studies. Researchers call this “statistically significant”.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Most studies miss it.</b> With 40 pupils, only 14% find the effect. The other 86% say “nothing found”, although the app works. The share of studies that find a real effect is called the <b>power</b>.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If a small study finds nothing, you've learned very little.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A study with 12 people found no effect. So the effect doesn't exist.”",
             "answer": "False.", "why": "Such a small study misses most real effects.", "key": {"value": False}},
            {"kind": "number", "q": "50 teams test our app, each with 40 pupils. About how many teams find the effect?",
             "answer": "7.", "why": "14% of 50 = 7.", "key": {"parts": [{"label": None, "value": 7, "tol": 0, "unit": "teams"}]}},
        ],
    },
    {
        "title": "The winner's curse",
        "segment": (62.9, 83.4),
        "figures": [{"t": 74.5, "caption": "Only big numbers pass."},
                    {"t": 83.0, "caption": "An honest study, and still a wrong headline."}],
        "body": [
            """<p><b>The lucky ones exaggerate.</b> The 14% that find something report 7.7 points on average. The truth is 3.</p>""",
            """<p><b>Why?</b> With 40 pupils, only differences of more than about 4 points pass as a find. A study that gets the right answer, 3, doesn't pass. So only those with good luck on top get through.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Nobody cheated.</b> The average of all 4,000 studies is right: 3 points. It only becomes wrong if we look at the finds alone. That happens when “nothing found” is never printed.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A big effect from a small study is probably too big.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A study with 30 people finds that a tea improves memory by 40%. A second study has 3,000 people. What do you expect if the tea works a little?",
             "options": ["A much smaller number", "The same 40%", "An even bigger number"],
             "answer": "A.", "why": "The small study probably passed because of luck on top. The large one doesn't need this luck.", "key": {"choice": 0}},
            {"kind": "mc", "q": "What would help readers most against the winner's curse?",
             "options": ["Print only the finds", "Print all studies, also those that found nothing", "Print the finds with bigger letters"],
             "answer": "B.", "why": "The average of all studies is right. The average of the finds isn't.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Plan the number",
        "segment": (83.4, 117.6),
        "figures": [{"t": 100.9, "caption": "A smaller effect needs many more people."},
                    {"t": 109.6, "caption": "Less noise is as good as more people."}],
        "body": [
            """<p><b>More pupils.</b> With 400, 82% of the studies find the effect, and they report 3.3 points.</p>""",
            """<p><b>Four times.</b> If the effect is only half as big, you need four times the pupils: 1,600. A third of the effect needs nine times the pupils. So think before you start: which effect would matter to me? Then choose the number.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Less noise.</b> A part of the noise is known: good pupils were already good last year. If we take last year's score into account, 200 pupils find the effect in 88% of the studies. Without it, it's 52%. The score must come from
before the coin, so that the app can't have changed it.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Decide the number before you start: small effects need many people, and good measurements save some of them.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "For an effect of 6 points, 100 pupils are enough. How many do you need for an effect of 2 points?",
             "answer": "900.", "why": "A third of the effect needs 3 × 3 = 9 times the pupils.", "key": {"parts": [{"label": None, "value": 900, "tol": 0, "unit": "pupils"}]}},
            {"kind": "mc", "q": "You test shoes for running. Which plan has the least noise?",
             "options": ["Every runner runs once, some with new shoes", "Every runner runs before the test, and you compare with their own earlier time", "You only ask the runners how it felt"],
             "answer": "B.", "why": "Fast runners were fast before. Their own earlier time removes this noise.", "key": {"choice": 1}},
        ],
    },
]
