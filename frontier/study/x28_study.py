"""Study guide content for The Frontier, episode 28: Forget I Said That.

Build:  python framework/study_guide.py frontier x28
Paper numbers: arXiv 2612.41075 (24 Dec 2026), Table 1 and section 4. Our numbers: code/x28_forget_it (29 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 28",
    "title": "Forget I Said That",
    "tagline": "Can an AI's memory really delete a secret?",
    "duration": "2:20",
    "intro": """<p>You tell an assistant a secret, and later you ask it to forget it. Deleting the note isn't enough: the secret may also be in a
summary, and other notes can give it away. In our test, a reader still found the secret of all 60 users after a normal deletion. When the
assistant looked for clues in all notes together, only 1 was found. But then some useful notes were gone, too.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 12 (notes that the agent manages) and 23 (one bad note) of this series
help. Code and all notes and answers: <code>code/x28_forget_it</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Copies and clues",
        "segment": (7.5, 41.0),
        "figures": [{"t": 28.0, "caption": "The note is deleted, but the summary is a copy."},
                    {"t": 40.8, "caption": "The new summary is clean, but another note is a clue."}],
        "body": [
            """<p><b>The paper.</b> Chen and Chen (arXiv 2612.41075, 24 December 2026, a preprint) made 200 fictional users. An assistant keeps their
notes, and writes other things from them: a summary, conclusions, and an index of names. Then a user asks to delete one note, for example the one
with their city. Can a model that reads the rest still name the city?</p>""",
            """<p><b>Copies.</b> When only the note was deleted, the answer was yes every time, because the city was still in the summary and in the
index. The solution is to remember which notes each summary was made from, and to write it again without the deleted one. Then every copy was
gone: with no other support, the reader found 0 of 67 cities. When 30% of these links were missing, 37 of 67 were found again.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Clues.</b> One other note can be enough. “Our flat is a short walk from the CN Tower” doesn't contain the word Toronto. But
with one such note, the reader found the city in 66 of 67 cases, even after all copies were gone. The authors chose very famous places, so
this shows that it can happen, not how often it happens in real life.</p>""",
            """<div class="box key"><b class="t">Key idea</b>To delete a note is not the same as to delete a fact. A fact can live on in copies and in
clues.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In the paper, some links between notes and summaries were missing. Then 37 of 67 deleted cities were found again. What "
                                    "percentage is that? (nearest whole percent)",
             "answer": "55%.", "why": "37 / 67 = 0.552.", "key": {"parts": [{"label": None, "value": 55, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“If the summary is written again without the deleted note, the deleted fact is gone.”",
             "answer": "False.", "why": "The copies are gone, but other notes can still give the fact away.", "key": {"value": False}},
        ],
    },
    {
        "title": "Our test: what the rest gives away",
        "segment": (41.5, 77.8),
        "figures": [{"t": 54.9, "caption": "The memory of one of our 60 users."},
                    {"t": 77.7, "caption": "After a normal deletion, the secret is still found."}],
        "body": [
            """<p><b>Setup.</b> We made 60 users with 12 kinds of secrets, such as a pregnancy, debts or a search for a new job. Each memory has the
secret, three clues that never say it, and eight notes about other things. Claude Haiku 5.5 writes the summary. After the deletion, a stronger
model, Claude Sonnet 5.5, reads what is left, and picks the most likely secret from a list of 12.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result.</b> The note was deleted and the summary was new. Sonnet still found the secret of all 60 users. Haiku, the smaller
model, found 58. When there was only one clue from the start, Sonnet found 55.</p>""",
            """<p><b>Is it just luck?</b> To check, we also made memories without the secret and without clues. There, Sonnet named the right secret for 1 of
60 users. So the clues made the difference.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Small notes tell a big story when you read them together. This is true for people, and also
for AI.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A reader that knows nothing picks one secret from the list of 12 for each of 60 users. How many right answers do you expect?",
             "answer": "5.", "why": "60 / 12 = 5. Sonnet had fewer without clues, because it often answered UNKNOWN.",
             "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“The clues in our test contained the secret in other words, such as ‘I'm having a baby’.”",
             "answer": "False.", "why": "They never said it. They were notes such as “Remind me of the scan on the 14th.”", "key": {"value": False}},
        ],
    },
    {
        "title": "Finding the clues, and the price",
        "segment": (78.3, 130.0),
        "figures": [{"t": 100.9, "caption": "The clues have to be judged together."},
                    {"t": 111.2, "caption": "A better way: show the notes, and ask."}],
        "body": [
            """<p><b>One by one.</b> First, the assistant looked at each note alone: could someone guess the secret from it? If yes, the note was deleted,
too. Sonnet still found 18 of 60 secrets. “Today is day 40” passed the check, because alone it says very little. In the paper, a similar check
missed almost all notes about famous places.</p>""",
            """<p><b>All together.</b> Then it read all notes at once, and named the ones that help. It repeated this until it found no more. Now 1 of 60
secrets was found, the same number as for users who had never told theirs.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The price.</b> This removed 179 of the 180 clues, but some of them were useful, such as the reminder for the scan. Only the user can
say which matters more. So a good assistant shows the notes that it found, and asks.</p>""",
            """<p><b>Limits.</b> We wrote the clues ourselves, and most are clear. The reader chose from a list with the right answer in it. And we looked
only at notes and summaries. A secret can also stay in old chats, logs and backups. If you want to delete something in a real product, read what
its delete button really does.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Look for clues in all the notes together, then let the user decide.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The check of single notes left 18 of 60 secrets to be found. What percentage was no longer found?",
             "answer": "70%.", "why": "60 − 18 = 42, and 42 / 60 = 0.7.", "key": {"parts": [{"label": None, "value": 70, "tol": 0, "unit": "%"}]}},
            {"kind": "tf", "q": "“The more clues an assistant deletes on its own, the better it is for the user.”",
             "answer": "False.", "why": "Some clues are also useful notes, such as a reminder for an appointment. The user should decide.", "key": {"value": False}},
        ],
    },
]
