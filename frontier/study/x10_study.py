"""Study guide content for The Frontier: Self-Improvement and Memory, episode 10: The Agent That Forgets.

Build:  python framework/study_guide.py frontier x10
Every number comes from code/x10_the_agent_that_forgets (memory_bench.py, agent.py, run_x10.py, 2026-12-02).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 10",
    "title": "The Agent That Forgets",
    "tagline": "Every session starts blank. The context window is all it has",
    "duration": "2:14",
    "intro": """<p>The second arc of the series is about <b>memory</b>. A language model keeps nothing between sessions:
whatever it should remember has to be put back into its context. We build one small agent and a benchmark on which
memory matters, then upgrade the agent's memory episode by episode. This episode sets up the benchmark and measures
the forgetful baseline: no memory, and the context window as the only memory.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How LLMs Work (the context window); arc 1 of this
series is not required. Code: <code>code/x10_the_agent_that_forgets</code> (Python with PyTorch and transformers;
about 2 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A benchmark where memory matters",
        "segment": (7.7, 54.6),
        "figures": [{"t": 21.6, "caption": "Arc 2: one agent, a better memory every episode."},
                    {"t": 41.3, "caption": "Ten made-up units in a chain with conversion rates; after each of 240 "
                                           "questions the agent is told the answer and the rule."},
                    {"t": 54.4, "caption": "Three scores: retention (146 questions), adaptation (36, rates changed at "
                                           "question 120) and transfer (49, two rules chained)."}],
        "body": [
            """<p>To study memory we need tasks where earlier lessons help later. Our benchmark is a made-up world of
ten units in a chain (glorp, glorb, blem, blen, crint, …, with look-alike names to cause interference). Each
neighbouring pair has a conversion rate from 2 to 6. The agent answers a stream of 240 questions such as “How many
blems is 6 glorbs?”; after each answer it is told the right answer and the rule (“The answer was 30, because 1 glorb =
5 blems.”). Rules can only be learned from that feedback, so only memory can carry them forward.</p>""",
            "{fig0}{fig1}",
            """<p>We score three things, following continual-learning benchmarks for agents: <b>retention</b> (a rule
seen before, 146 questions), <b>adaptation</b> (at question 120 three rates change; questions on them afterwards
punish stale memories, 36 questions) and <b>transfer</b> (two neighbouring rules chained in one question, 49
questions). 9 questions use a rule for the first time and cannot be answered.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A memory benchmark needs lessons that only feedback teaches,
interference, a change of rules, and questions that combine what was learned.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "1 glorp = 5 glorbs and 1 glorb = 5 blems. How many blems is 3 glorps?",
             "answer": "75.", "why": "3 × 5 × 5.",
             "key": {"parts": [{"label": None, "value": 75, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "No memory, and the context window",
        "segment": (55.1, 89.7),
        "figures": [{"t": 78.7, "caption": "No memory 7.1%; last 5 lessons 22.5%; last 20 20.4%; everything up to 1,500 "
                                           "tokens 27.5% at 30 times the prompt size."},
                    {"t": 89.5, "caption": "Stale memory: after the change, “How many crints is 3 blens?” is 9; the long "
                                           "context and the window both say 12, the old rate."}],
        "body": [
            """<p>The agent is Qwen2.5-0.5B-Instruct. With <b>no memory</b> it gets 7.1% overall, guessing (0% on
adaptation and transfer). Giving it the <b>context window as memory</b>: the last 5 lessons 22.5%, the last 20 20.4%,
everything up to 1,500 tokens 27.5%. The long context costs 1,373 prompt tokens per question against 44 with no
memory, about 30 times as many, and helps little: a model this small does not find the right line among many.
Accuracy also falls as rules accumulate: the 5-line window scores 38% on the first 40 questions and 17% on the last
40.</p>""",
            "{fig0}",
            """<p>Context memories also hold on to <b>stale</b> rules. After the change, “How many crints is 3 blens?” has
the answer 9 (new rate 3); both the 5-line window and the long context answered 12, the old rate of 4.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>The context window is a poor memory for a small model: more
lines cost more and help little, and old lines go stale.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times more prompt tokens did the long context use than no memory (1,373 vs "
                                    "44; nearest whole number)?",
             "answer": "31.", "why": "1,373 / 44 ≈ 31.",
             "key": {"parts": [{"label": None, "value": 31, "tol": 1, "unit": None}]}},
        ],
    },
    {
        "title": "An upper bound",
        "segment": (90.2, 108.1),
        "figures": [{"t": 107.9, "caption": "Oracle (handed exactly the rules): 75% overall, retention 91%, adaptation "
                                            "100%, transfer 6%: it does one step and stops."}],
        "body": [
            """<p>To see how much a perfect memory could give, an <b>oracle</b> hands the model exactly the rule or rules
each question needs, at their current rate. It scores 75%: retention 91%, adaptation 100%. But transfer stays at
6%: even with both rules in front of it, the model chains them rarely (“How many crinths is 6 blens?”: right 72, it
answered 24, one step). For this model, transfer tests reasoning, not memory; later memories cannot be expected to
fix it.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>An oracle shows how far memory alone can take the agent: 75%
here, with transfer limited by reasoning.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A better memory will raise transfer to the level of retention.”",
             "answer": "False (for this model).", "why": "The oracle already gives the rules, and transfer is still 6%: "
                                                         "the limit is chaining, not recalling.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "What a memory has to do",
        "segment": (108.6, 125.8),
        "figures": [{"t": 119.3, "caption": "The gap between the long context (27.5%) and the oracle (75%) is what a memory "
                                            "has to close: the right lines, not more lines."},
                    {"t": 125.6, "caption": "In code, a memory has two methods: recall before each question, store after "
                                            "each answer."}],
        "body": [
            """<p>The gap between the best context window (27.5%) and the oracle (75%) is what a memory system has to
close. The lesson of this episode is that the model needs the <b>right</b> lines, the rules this question uses at
their current rates, not more lines. Every memory in the next episodes has the same interface: <code>recall(question)</code>
returns the lines placed before the question, and <code>store(feedback)</code> is called after every answer.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>A good memory selects; the next episode starts with
retrieval.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The memory interface.",
             "code": """class Memory:
    def recall(self, question):    # lines put before the question
        ...
    def store(self, feedback):     # called after every answer
        ...""",
             "answer": "agent.py defines NoMemory, Window, Full and Oracle; write one that keeps only the newest line for "
                       "each rule.",
             "why": "Every memory in the arc plugs into the same two methods."},
        ],
    },
]
