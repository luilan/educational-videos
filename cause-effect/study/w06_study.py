"""Study guide content for Why? Cause and Effect, episode 6: Don't Stop at the Good Moment.

Build:  python framework/study_guide.py cause-effect w06
Our numbers: code/w06_good_moment (31 Dec 2026). The shop is made up.
"""

LESSON = {
    "series": "Why? Cause and Effect, From Scratch",
    "label": "Episode 6",
    "title": "Don't Stop at the Good Moment",
    "tagline": "How looking creates a winner",
    "duration": "1:58",
    "intro": """<p>A coin decided, and there were enough people. Can a test still go wrong? Yes, if you look at the results every day, and stop when they look good. This episode shows how often that creates a winner from nothing, and two repairs.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4 and 5 (the coin, and what counts as a find). The shop is made up: both buttons are exactly equal. Code: <code>code/w06_good_moment</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "A line that wanders",
        "segment": (16.9, 45.9),
        "figures": [{"t": 36.8, "caption": "Two equal buttons. The line crosses a limit, and comes back."},
                    {"t": 45.4, "caption": "One look at the end: 5% false winners."}],
        "body": [
            """<p><b>The test.</b> A coin sends each visitor to the blue or the orange button. Both get a click in 10% of the visits. The plan is 20,000 visitors.</p>""",
            """<p><b>Who is ahead?</b> By chance, one button is always a bit ahead. So the line wanders. We say that a button wins if the line is outside the two limits.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The deal.</b> The limits are made for one look. Then chance crosses them in 5% of the tests. That means five false winners in a hundred tests of equal buttons. We accept that.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The usual “5% false winners” is a promise for one look, at a time that was fixed before.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A company runs 200 tests of equal buttons and looks once at the end of each. How many false winners do you expect?",
             "answer": "10.", "why": "5% of 200 = 10.", "key": {"parts": [{"label": None, "value": 10, "tol": 0, "unit": "false winners"}]}},
            {"kind": "tf", "q": "“If two buttons are equal, the line stays exactly on zero.”",
             "answer": "False.", "why": "Chance always puts one of them a bit ahead. The line wanders.", "key": {"value": False}},
        ],
    },
    {
        "title": "Every look is a new chance",
        "segment": (45.9, 79.7),
        "figures": [{"t": 54.8, "caption": "Our first twenty tests, with 100 looks each."},
                    {"t": 72.0, "caption": "More looks, more false winners."}],
        "body": [
            """<p><b>A hundred looks.</b> Now we look again and again, and stop at the first winner. In our first twenty tests, nine find a winner. At the planned end, there's none.</p>""",
            """<p><b>The numbers.</b> In 20,000 tests, five looks give 14% false winners, twenty looks 25%, and a hundred looks 37%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why?</b> Chance needs to cross the limit only once, at any of the looks. And you only stop when it's on your side. If the tests had gone on, 86% of these winners would have been gone at the end.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If you stop when it looks good, it always looks good when you stop.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "Somebody throws darts until one hits the center, and then says: “Look, I hit it!” Why is this like our test?",
             "options": ["Darts are dangerous", "They stop at the first good moment", "They throw only once"],
             "answer": "B.", "why": "If you may go on until it works, a success shows very little.", "key": {"choice": 1}},
            {"kind": "mc", "q": "A team says: “The result isn't good enough yet. Let's test some more people and look again.” What happens to the false winners?",
             "options": ["More of them", "Fewer of them", "Nothing changes"],
             "answer": "A.", "why": "It's one more look. The team wouldn't add people if the result was already good.", "key": {"choice": 0}},
        ],
    },
    {
        "title": "Two repairs",
        "segment": (79.7, 106.0),
        "figures": [{"t": 98.8, "caption": "A stricter limit: 5% again, and fewer visitors."},
                    {"t": 105.5, "caption": "The price."}],
        "body": [
            """<p><b>Repair 1: look once.</b> Decide the number of visitors first, and look at the end. This is simple and exact. But you have to wait, even if one button is clearly better.</p>""",
            """<p><b>Repair 2: a stricter limit.</b> Decide first that you'll look ten times, and make the limit stricter. Then the false winners are back at 5%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>What you win.</b> If one button is really better, 11.5% instead of 10%, the test typically stops after 10,000 of the 20,000 visitors.</p>""",
            """<p><b>What you pay.</b> You miss the better button in 14% of the tests, instead of 7%. And the difference that you report is still too big: 2.1 points on average instead of 1.5. That's the winner's curse again.</p>""",
            """<div class="box key"><b class="t">Key idea</b>You may look early, but plan it before you start, and ask for a bigger difference.</div>""",
        ],
        "exercises": [
            {"kind": "mc", "q": "A test of a new medicine has a plan: three looks, with a stricter limit. At the second look, the limit is crossed. May they stop?",
             "options": ["Yes, it was planned with a stricter limit", "No, a test may never stop early", "Only if they like the result"],
             "answer": "A.", "why": "The looks were planned, and the limit was made for three looks.", "key": {"choice": 0}},
            {"kind": "tf", "q": "“With the stricter limit, you find a really better button more often than with one look at the end.”",
             "answer": "False.", "why": "A bit less often: 86% instead of 93%. That's the price for stopping early.", "key": {"value": False}},
        ],
    },
]
