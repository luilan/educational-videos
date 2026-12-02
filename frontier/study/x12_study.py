"""Study guide content for The Frontier: Self-Improvement and Memory, episode 12: Memory the Agent Manages.

Build:  python framework/study_guide.py frontier x12
Every number comes from code/x12_memory_the_agent_manages (notes.py; 2026-12-02) and episodes 10-11.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 12",
    "title": "Memory the Agent Manages",
    "tagline": "Give the agent tools to keep its own notes",
    "duration": "2:15",
    "intro": """<p>MemGPT gives a model tools to manage its own memory. Our small agent got a 12-note notebook and
one tool call after every lesson. The 0.5B model copied whole lessons; a 4B keeper wrote clean rules but replaced the
wrong notes; both scored like a plain window. Taking the bookkeeping away worked: when each rule is filed under a
<b>key</b> (its pair of units), new numbers overwrite old ones, and recalling by the question's own key reaches 65%
overall and 92% after the rules change, against 39% for retrieval.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 10-11 of this series (the benchmark, retrieval);
the Agents series on tool calls. Code: <code>code/x12_memory_the_agent_manages</code> (Python with PyTorch and
transformers; about 5 hours on a CPU, Qwen3-4B needs ~16 GB of RAM).</div>""",
}

CONCEPTS = [
    {
        "title": "Memory as a tool",
        "segment": (7.7, 32.4),
        "figures": [{"t": 22.4, "caption": "MemGPT (UC Berkeley, Oct 2023): the model manages its memory with function "
                                           "calls: add, replace, delete."},
                    {"t": 32.2, "caption": "Our setup: a 12-note notebook put before every question; after each lesson "
                                           "a keeper makes one tool call."}],
        "body": [
            """<p>Retrieval (episode 11) recalls by similarity, so after a rule changes it keeps finding the old one.
<b>MemGPT</b> (Packer et al., arXiv 2310.08560, October 2023) treats memory like an operating system treats storage:
the model itself moves information in and out of a small active context through function calls. Memory becomes a
<b>tool</b> the agent uses, not a cache that fills itself.</p>""",
            "{fig0}",
            """<p>Here the agent has a notebook of at most 12 notes, shown before every question. After each lesson a
<b>keeper</b> sees the numbered notebook and the lesson and makes one native tool call: add_note(text),
replace_note(number, text), delete_note(number), or no change. When the notebook is full, adding drops the oldest
note.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>An agent-managed memory decides itself what to write, replace
and delete.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why should replace_note help after a rule changes, compared with retrieval?",
             "answer": "Replacing the old note removes the out-of-date rate, so it can no longer be recalled; retrieval "
                       "keeps every old line and may recall it.",
             "why": "Overwriting deletes the stale memory instead of adding a competing one."},
        ],
    },
    {
        "title": "Who keeps the notebook",
        "segment": (32.9, 61.6),
        "figures": [{"t": 46.1, "caption": "The 0.5B model as keeper: 180 adds, 19 replaces, whole lessons copied: the "
                                           "notebook became the last 12 lessons; 17%."},
                    {"t": 61.4, "caption": "Qwen3-4B as keeper: clean rules, 199 replaces often on the wrong note, four "
                                           "copies of one rule; 22.5%, like a 5-line window."}],
        "body": [
            """<p>When the answering model (Qwen2.5-0.5B-Instruct) keeps its own notebook, it mostly adds whole lessons
word for word (180 adds, 19 replaces, a few broken notes). With a 12-note cap the notebook becomes the last 12 lessons:
17.1% overall.</p>""",
            "{fig0}",
            """<p>A model about eight times larger as the keeper (Qwen3-4B, thinking off; the 0.5B model still answers)
writes clean rules like "1 blen = 3 crints" and uses replace 199 times, but often on the wrong note, overwriting other
rules, and ends with four copies of "1 farn = 5 farms": 22.5%, the same as a window of the last 5 lines. Prompting
mattered too: a plain-text command format failed completely in pilots.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Managing free-form notes is bookkeeping, and small models are
bad bookkeepers.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The 4B keeper did better because it wrote general rules instead of whole lessons.”",
             "answer": "False (mostly).", "why": "Its notes were cleaner, but replacing the wrong notes and duplicating rules "
                                                 "left it at 22.5%, no better than a 5-line window.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "A key for writing",
        "segment": (62.1, 80.9),
        "figures": [{"t": 80.7, "caption": "The model writes only the rule; the tool files it under its unit pair, so a new "
                                           "number overwrites the old one. Right rule in memory 85%, but shown every fact "
                                           "the agent scores 22% (3% after the change)."}],
        "body": [
            """<p>Next, the bookkeeping is taken away. After each lesson the 0.5B model only writes the rule it learned
("1 crint = 4 crinths"); the tool files it under the key (crint, crinth), so a new number for the same pair replaces the
old one. Now the right current rule is in memory for 85% of questions, and an old rate for only 8% of post-change
questions.</p>""",
            """<p>But reading is the other half. Shown every stored fact (about 18, some wrong, like "1 crinth = 50
dovelts"), the small model answers 21.7% overall and 2.8% after the change.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>A key makes overwriting exact; it does not help an agent that
is shown everything.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The memory had the right rule for 85% of questions, but the agent answered 21.7% "
                                    "right. Assume every right answer had the right rule in memory: what share of the "
                                    "questions with the right rule were still answered wrong (whole percent)?",
             "answer": "About 74%.", "why": "21.7 of the 85 points were right: 1 − 21.7 / 85 ≈ 0.74.",
             "key": {"parts": [{"label": None, "value": 74, "tol": 1, "unit": "%"}]}},
        ],
    },
    {
        "title": "A key for reading",
        "segment": (81.4, 109.0),
        "figures": [{"t": 96.0, "caption": "Facts about either unit: 19% / 8% after the change. The question's own pair: "
                                           "65% / 92%. Retrieval (episode 11): 63% / 39%."},
                    {"t": 108.8, "caption": "Task 151: retrieval recalls the old answer (42); the keyed memory recalls "
                                            "“1 crint = 4 crinths.” and the agent answers 28."}],
        "body": [
            """<p>Recalling only facts that share a unit with the question (2-5 lines) does not help: 18.8%. Recalling
only the fact filed under the question's own pair of units ("How many crinths is 7 crints?" → key (crint, crinth))
gives 65.4% overall, 82.2% retention and 91.7% after the change, against 38.9% for retrieval and 100% for the oracle.
The key is read from the question by code, not by the model.</p>""",
            "{fig0}",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Recall by key returns exactly the current fact, so the change
is handled cleanly.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does the exact lookup still score only 6% on transfer questions (two rules "
                                   "chained)?",
             "answer": "A two-step question's pair (e.g. glorp → blem) was never filed, so the lookup falls back to facts "
                       "about either unit, and the small model then has to chain two rules, which it rarely does.",
             "why": "Transfer needs composition, not lookup."},
        ],
    },
    {
        "title": "Writing and reading",
        "segment": (109.5, 127.6),
        "figures": [{"t": 122.3, "caption": "Managing memory = writing + reading; a key makes both exact; here code chose "
                                            "the key."},
                    {"t": 127.4, "caption": "File each fact under its pair of units; look up the question's pair."}],
        "body": [
            """<p>Managing memory has two halves. Writing: what to keep and what to overwrite. Reading: what to put in
front of the model. A key makes both exact: overwrite by key, recall by key. In this episode the key was chosen by code;
the small model could not keep free notes in order, and even a 4B keeper filed them badly.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Structure (a key) does what the small model's judgment could
not: overwrite stale facts and recall the current one.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A keyed fact memory.",
             "code": """facts[(a, b)] = f"1 {a} = {n} {b}s"     # store
target, source = parse(question)
recalled = [facts[(source, target)]]     # recall""",
             "answer": "notes.py runs every variant; results_exact.json holds the keyed lookup.",
             "why": "Three lines give overwrite-by-key and recall-by-key."},
        ],
    },
]
