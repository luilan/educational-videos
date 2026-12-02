"""Study guide content for The Frontier: Self-Improvement and Memory, episode 15: A Model That Designs Its Own Memory.

Build:  python framework/study_guide.py frontier x15
Every number comes from code/x15_a_model_that_designs_its_own_memory (alma.py, ceiling.py; 2026-12-02) and
episodes 10-12.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 15",
    "title": "A Model That Designs Its Own Memory",
    "tagline": "Let a meta agent write the memory as code",
    "duration": "2:14",
    "intro": """<p>Every memory in episodes 10-14 was designed by hand. ALMA lets a <b>meta agent</b> design memory as
code instead. Given only an archive of designs and their scores, Claude wrote, in its first round, a rule table with
rule chaining that scores 95% on our benchmark: above our hand-made oracle (75%) and exactly at the ceiling of what any
memory can know. Later rounds added nothing. The gain came from structure, and part of the agent's job moved into the
memory.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 10-12 of this series (the benchmark, retrieval,
keyed memory) and episode 8 (rewriting the harness). Code: <code>code/x15_a_model_that_designs_its_own_memory</code>
(Python with PyTorch and transformers, plus the <code>claude</code> CLI; about 30 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Meta-agent search over memory designs",
        "segment": (7.7, 43.0),
        "figures": [{"t": 21.9, "caption": "ALMA (Feb 2026): a meta agent reads an archive of designs and scores, writes a "
                                           "new design as code, evaluates it, and adds it to the archive."},
                    {"t": 42.8, "caption": "Our meta agent: Claude with no tools. Seed designs on the practice stream: "
                                           "18%, 21%, 65%."}],
        "body": [
            """<p><b>ALMA</b> (Xiong, Hu and Clune, arXiv 2602.07755, February 2026) searches over memory designs with
a <b>meta agent</b>: it samples designs from an archive, reads their code and evaluation logs, writes a new design as
code, and the design is evaluated and added to the archive. Code is the search space, so in principle any memory can
be found.</p>""",
            "{fig0}",
            """<p>Our meta agent is Claude, called with no tools: it only returns code. Each design is a Python class with
episode 10's interface (recall and store), checked before running (only a few standard modules, no file, network or
system access) and evaluated with the 0.5B agent on a practice stream of 240 questions; the best design is then run
once on the test stream. The archive starts with three seeds: no memory (18.3% on practice), the last five lessons
(21.3%) and word-overlap retrieval (65.4%).</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Memory design becomes a search problem: propose code, measure
it, keep the archive.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why search on a practice stream and report the test stream separately?",
             "answer": "The meta agent sees practice scores and failures; a design tuned to them could overfit that "
                       "stream. One run on an unseen stream measures how well the design generalizes.",
             "why": "The same reason models are tested on held-out data."},
        ],
    },
    {
        "title": "Round 1: a rule table with chains",
        "segment": (43.5, 73.1),
        "figures": [{"t": 59.1, "caption": "Round 1: rule table (newest value wins), direct rule or a chain of two rules, "
                                           "combined rate and method; two-step questions 13% → 96%."},
                    {"t": 72.9, "caption": "Test stream: round 2's design 95%, oracle 75%, keyed memory 65%, retrieval "
                                           "63%, no memory 7%."}],
        "body": [
            """<p>In its first round the meta agent wrote a rule table: every lesson is parsed into a rule and the
newest value wins (episode 12's best idea, rediscovered). On recall it finds the direct rule or chains two rules with a
graph search, and states the combined rate and a one-line method ("number of crinths = number of blens x 12").
Practice score: 95.0%; two-step questions went from 13% (retrieval) to 96%.</p>""",
            "{fig0}",
            """<p>Round 2 made the parsing sturdier and added a fill-in line with the multiplication to do; it scored
95.8% on practice and was chosen. On the test stream it scores 95.0%, against 75.0% for episode 10's oracle (which
gives the needed rules but no chaining), 65.4% for episode 12's keyed lookup and 62.9% for retrieval.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A meta agent found, in one step, the structure we built over
three episodes, and added the missing piece: chaining.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "1 blen = 3 crints and 1 crint = 4 crinths. How many crinths is 6 blens?",
             "answer": "72.", "why": "6 × 3 × 4 = 72 (the combined rate is 12).",
             "key": {"parts": [{"label": None, "value": 72, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "The ceiling, and polishing",
        "segment": (73.6, 96.0),
        "figures": [{"t": 86.7, "caption": "Unknowable questions: 9 rules asked for the first time and the first question "
                                           "after each of the 3 changes; ceiling 228/240 = 95.0%."},
                    {"t": 95.8, "caption": "Rounds 3-6 added guesses and repairs; the practice score stayed at 94-96%."}],
        "body": [
            """<p>Some questions no memory can answer: a rule asked for the first time (9 questions) and the first
question after each of the three changes (3 questions, whose new number has not been seen yet). That makes the ceiling
228 of 240 = 95.0%, and round 2's design reaches it exactly on the test stream (<code>ceiling.py</code> replays the
memory and confirms which questions it cannot know).</p>""",
            "{fig0}",
            """<p>The meta agent did not know this. Rounds 3-6 added guesses for rules never seen and repairs for stale
rules in the feedback (which never occur: the feedback is always current), and practice scores stayed flat at
94.2-95.8%.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Know the ceiling: past it, search only adds complexity.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A better memory design could answer the first question after a rule changes.”",
             "answer": "False.", "why": "The new number appears only in that question's feedback, after the answer; no "
                                        "memory has seen it yet.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Who does the thinking?",
        "segment": (96.5, 122.2),
        "figures": [{"t": 110.0, "caption": "Question 152: the memory recalls both rules, the combined rate and “So compute: "
                                            "6 x 12”; the 0.5B agent answers 72."},
                    {"t": 122.0, "caption": "A model designed a far better memory, fast; the gain came from structure; "
                                            "part of the agent's job moved into the memory."}],
        "body": [
            """<p>The best design does most of the reasoning: it finds the rules, chains them, and writes out the
multiplication; the 0.5B agent only multiplies. It never writes the answer itself (the answer appears in the recalled
lines for 0% of questions). Six design calls cost $0.88 in total. As with the harness in episode 8, improving the
system around a small model can matter more than the model.</p>""",
            "{fig0}",
            """<p>So a model can design a memory far better than our hand-made ones, quickly. But the gain came from
structure (rules, a key, a chain), and part of the agent's job moved into the memory: whether that counts as a better
memory or a smarter agent is a question for the finale.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A designed memory can do part of the agent's reasoning, so
measure the system, not just the recall.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The archive loop.",
             "code": """for round in range(6):
    design = ask_meta(archive)
    check(design["code"])
    score = evaluate(design["code"])
    archive.append({**design, "score": score})""",
             "answer": "alma.py runs it; runs/design_<n>.py holds every design.",
             "why": "Propose, check, measure, keep."},
        ],
    },
]
