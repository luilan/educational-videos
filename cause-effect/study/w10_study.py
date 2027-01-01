"""Study guide content for Why? Cause and Effect, episode 10: Don't Control for Everything.

Build:  python framework/study_guide.py cause-effect w10
Our numbers: code/w10_dont_control (1 Jan 2027). Town, school and course are made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 10",
    "title": "Don't Control for Everything",
    "tagline": "Holding a thing equal can create the mistake",
    "duration": "2:33",
    "intro": """<p>Holding a hidden third thing equal repairs a comparison. So why not hold everything equal, to be safe? This episode shows two kinds of columns that should stay out.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 2 (the hidden third) and episode 4 (why a coin decides). The town, the school and the course are made up, so we know the truth. Code:
<code>code/w10_dont_control</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "One result, two causes",
        "segment": (20.7, 70.2),
        "figures": [{"t": 42.3, "caption": "No direction in the town, a clear one in the school."},
                    {"t": 57.1, "caption": "A collider: two arrows meet in one result."}],
        "body": [
            """<p><b>The town.</b> Talent and hard work have nothing to do with each other. The correlation of our 400 children is 0.02.</p>""",
            """<p><b>The school</b> takes the best 20%, and both count in the exam. Among these 80 children, the correlation is −0.62: more talent, less work.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> With little talent, you only get in with very hard work. Children with little of both aren't there. A result with two causes is called a collider. If you look at only one result, its causes seem connected.</p>""",
            """<p><b>Two dice</b> show it, too. They're independent. But if you know that the sum is 7, the first one tells you the second one.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If you choose people by a result, the causes of this result can seem connected, even if they aren't.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Two dice have the sum 9. The first one shows 4. What does the second one show?",
             "answer": "5.", "why": "9 − 4 = 5. Only because you know the sum, one die tells you about the other.", "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": None}]}},
            {"kind": "mc", "q": "In a made-up city, a restaurant stays open if the food is good or the view is good. Food and view are independent when restaurants start. What do you see in the ones that are still open?",
             "options": ["A great view comes with better food", "A great view comes with worse food", "No connection"],
             "answer": "B.", "why": "Without a view, a restaurant only stays open with good food. With a view, bad food is enough. So among the open ones, a great view goes with worse food on average.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "Which columns belong in the table?",
        "segment": (70.2, 119.3),
        "figures": [{"t": 92.0, "caption": "Drive came before, words are in the middle, the club is a common result."},
                    {"t": 118.2, "caption": "Only one of the five lines finds the truth."}],
        "body": [
            """<p><b>The truth:</b> a language course brings 10 points in the test, 8 of them because people learn new words.</p>""",
            """<p><b>Hold nothing equal:</b> 18 points, because people with more drive take the course more often. <b>Hold the drive equal:</b> 10, correct.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The middle step.</b> If you compare only people who know equally many words, you hide what the course did for the words. What's left is 2.</p>""",
            """<p><b>The common result.</b> The club takes people from the course, and people with a good test. With drive and club held equal, we get 4.</p>""",
            """<p><b>Everything together</b> gives −1, and this line explains the test best: 83%, against 65% for the correct one.</p>""",
            """<div class="box key"><b class="t">Key idea</b>More columns can make the prediction better and the answer about the cause worse.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In another world, a course brings 12 points: 9 through new words, and the rest directly. Nothing else plays a role. You hold the words equal. How many points do you find?",
             "answer": "3.", "why": "12 − 9 = 3. The way through the words is blocked.", "key": {"parts": [{"label": None, "value": 3, "tol": 0, "unit": "points"}]}},
            {"kind": "tf", "q": "“Our line explains 90% of the results, so it also has the right effect of the course.”",
             "answer": "False.", "why": "In our world, the line that explained the most had the wrong answer.", "key": {"value": False}},
        ],
    },
    {
        "title": "Ask when it happened",
        "segment": (119.3, 143.0),
        "figures": [{"t": 127.9, "caption": "Even with a coin, holding everything equal hides the effect."},
                    {"t": 142.0, "caption": "A rule of thumb, and its limit."}],
        "body": [
            """<p><b>With a coin,</b> nothing has to be held equal: we find 10. But with words and club in the table, we get 0. So a good experiment can be spoiled at the desk.</p>""",
            """<p><b>The rule.</b> A column from before the cause that could move both: hold it equal. A column from after the cause: leave it out, if you want the whole effect.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>It isn't perfect.</b> We built a world where a column from before does harm: 5 instead of 10. It's a common result of two hidden things. So draw the arrows first, and say why you believe in them.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Before you hold something equal, ask: did it come before the cause, or after?</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "You want to know how much a new plant food helps plants grow. Which column should you hold equal?",
             "options": ["Number of leaves a month after the food", "Size of the plant before the food", "Prize for the most beautiful plant at the end"],
             "answer": "B.", "why": "The size before could matter for both. The leaves are a middle step, and the prize is a result.", "key": {"choice": 1}},
            {"kind": "tf", "q": "“A coin decided who got the food. So it does no harm to also hold the number of leaves at the end equal.”",
             "answer": "False.", "why": "More leaves may be exactly the way the food helps. Then you hide the effect, coin or not.", "key": {"value": False}},
        ],
    },
]
