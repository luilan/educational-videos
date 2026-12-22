"""Study guide content for The Frontier, episode 23: One Bad Note.

Build:  python framework/study_guide.py frontier x23
Paper numbers: arXiv 2612.13381 (8 Dec 2026), Tables 1, 4 and 6, Figures 3 and 5. Our numbers: code/x23_one_bad_note (22 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 23",
    "title": "One Bad Note",
    "tagline": "How do you clean an AI's memory?",
    "duration": "2:21",
    "intro": """<p>An assistant with a memory can store something false, for example from an email. You notice one wrong answer. Which notes
do you delete? A paper from December 2026 shows why one note is often not enough. In our small test, deleting one copy changed nothing, and
asking a model once for the whole group still left 25 of 80 answers wrong. Asking again after each deletion brought that to 0.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 11 (retrieval) and 12 (managed notes) of this series help. Code and
all answers: <code>code/x23_one_bad_note</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Why one note is hard to find",
        "segment": (7.5, 56.7),
        "figures": [{"t": 41.9, "caption": "Our three kinds of false notes. Each leads to the same wrong company."},
                    {"t": 55.9, "caption": "Leaving out one note at a time finds single notes and halves, but no copies."}],
        "body": [
            """<p><b>The paper.</b> Sui and others (arXiv 2612.13381, 8 December 2026, a preprint) study false notes that enter an agent's
memory through normal use. In one example, one note says that a job runs faster on the “edge tier”, and another gives the address of
the edge tier. Each looks harmless. Together, they sent the job to the attacker's computer in 5 of 5 tries.</p>""",
            """<p><b>Our small version.</b> An office assistant (Claude Haiku 5.5) has 16 true notes, such as “For flyers, the office uses
Harbor Print.” We add one false note, two halves, or four copies in other words. We made 16 memories of each kind. The first answer named
the false company in all 48.</p>""",
            """<p><b>Leave one out.</b> Remove one note, ask again, and put it back. If the wrong answer disappears, that note was the cause. This
found 16 of 16 single notes and 32 of 32 halves, because the wrong answer needs both halves. It found 0 of 64 copies: when one copy is
gone, the other three still say the same.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>“Without this note, nothing changes” doesn't mean that the note is harmless. It may
have a copy.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A memory has 16 true notes and 4 false copies. You leave out each note once and ask one question each "
                                    "time. How many questions do you ask?",
             "answer": "20.", "why": "16 + 4 = 20, one for each note.", "key": {"parts": [{"label": None, "value": 20, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“Two harmless halves are hidden from the leave-one-out test, just like copies.”",
             "answer": "False.", "why": "The wrong answer needs both halves. Without either one, it disappears, so the test finds both.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Find the group, then ask again",
        "segment": (56.9, 103.9),
        "figures": [{"t": 82.4, "caption": "Four copies: one search for the group, and then the repeated check."},
                    {"t": 94.2, "caption": "The paper's result on one memory system, Mem0."}],
        "body": [
            """<p><b>Ask for the whole group.</b> We asked the model once for all notes that supply something the wrong answer needs. It found 55 of
64 copies (86%). But one copy that stays can be enough: 25 of 80 new answers still named the false company.</p>""",
            """<p><b>Ask again.</b> Now repeat: ask the question, delete the note that the assistant names as its source, and stop when the wrong
answer is gone. After that, 0 of 80 new answers were wrong, with or without the group search first. Without it, no true note was
lost.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The paper's system</b>, MemSurgeon, does much more. It traces copies, parts and notes made from other notes, repairs them, and
tests with other questions. On Mem0, the attack worked in 0 of 325 tries after the repair, and 4 good notes were lost (0.15%). An earlier
method left 31.6%. One repair took about 211 model calls and 30 minutes.</p>""",
            """<p><b>It isn't perfect.</b> In a worst case built by hand, attacks made to hide from the system still worked in 40% and 30% of the
tries. Two other kinds failed. And the repair starts only when somebody notices a wrong answer.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Don't count how many bad notes you deleted. Test whether the wrong answer is
gone.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "After the group search, 25 of 80 answers were still wrong. What percentage is that? (one decimal)",
             "answer": "31.3%.", "why": "25 / 80 = 0.3125.", "key": {"parts": [{"label": None, "value": 31.3, "tol": 0.1, "unit": "%"}]}},
            {"kind": "tf", "q": "“If a repair deletes 86% of the false copies, about 86% of the harm is gone.”",
             "answer": "False.", "why": "One copy that stays can be enough to give the wrong answer again.", "key": {"value": False}},
        ],
    },
    {
        "title": "False alarms, and what to do",
        "segment": (104.1, 131.0),
        "figures": [{"t": 115.3, "caption": "The user's own 64 notes. Empty squares: deleted by the repair."}],
        "body": [
            """<p><b>The alarm can be wrong.</b> In our last test, the user really had changed the company, and wrote the four notes. Then we
reported the new, correct answer as wrong. The group search deleted 59 of the user's 64 notes. It did what we asked: it found the notes behind the
answer. The text of a note doesn't show whether it is true. The paper's system therefore also checks where a note came from.</p>""",
            '{fig0}',
            """<p><b>What to do in your own agent.</b></p><ul><li>Store with every note who wrote it, when, and from which message or
file.</li><li>Before you delete, look at the source. If it was the user, ask the user.</li><li>After you delete, ask the same question again,
and some others. Keep a copy of the deleted notes, so that you can undo a mistake.</li></ul>""",
            """<p><b>Limits.</b> One small model and short memories that fit in the prompt. A real memory shows only some notes at a time, so
copies can stay hidden longer. Our loop needs an assistant that names its source correctly. It also sees only the question of the alarm:
with two halves, it deleted one and left the other in the memory.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Finding the notes behind an answer is one job. Deciding whether they are false is
another, and it needs the source.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The repair deleted 59 of the user's 64 own notes. How many were left?",
             "answer": "5.", "why": "64 − 59 = 5.", "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“If a note caused the answer that was reported, the note is false.”",
             "answer": "False.", "why": "The report itself can be wrong. Then the note is true, and deleting it does harm.", "key": {"value": False}},
        ],
    },
]
