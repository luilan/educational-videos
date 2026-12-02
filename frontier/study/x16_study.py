"""Study guide content for The Frontier: Self-Improvement and Memory, episode 16: Does Memory Make It Better? (finale).

Build:  python framework/study_guide.py frontier x16
Every number comes from code/x16_does_memory_make_it_better (scoreboard.py; 2026-12-02), which reads episodes 10-15,
and from episodes 4, 8, 13 and 14.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 16",
    "title": "Does Memory Make It Better?",
    "tagline": "Fourteen memories, one benchmark",
    "duration": "2:11",
    "intro": """<p>The finale puts every memory of episodes 10-15 on one scoreboard: the same 240 questions, the same
small agent. Memory helps a lot, from 7% with none to 95% (the ceiling) with the memory Claude designed, but only
memory with structure. Putting the right rule in front of the agent is not enough: the long context did that 95% of the
time and scored 28%. And across both parts of the series, the big gains came from the system around the small model,
not from changing the model itself.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 10-15 of this series; episodes 4 and 8 for
part 1. Code: <code>code/x16_does_memory_make_it_better</code> (reads the earlier results; under a minute).</div>""",
}

CONCEPTS = [
    {
        "title": "The scoreboard",
        "segment": (7.7, 44.9),
        "figures": [{"t": 31.7, "caption": "Fourteen memories on one benchmark: no memory 7%, long context 28%, agent notes "
                                           "~20%, retrieval 63%, keyed lookup 65%, oracle 75%, designed memory 95% "
                                           "(ceiling 95%)."},
                    {"t": 44.7, "caption": "Each kind fixed one axis: retrieval keeps rules, a key handles changes, only "
                                           "the designed memory chains rules for two-step questions."}],
        "body": [
            """<p>Fourteen memories from episodes 10-15 ran on the same 240-question stream with the same answering model
(Qwen2.5-0.5B-Instruct). No memory: 7.1%. Context windows and a long context: 20-28%. Notes the agent keeps itself:
17-23%. Retrieval: 55-63%. A keyed lookup: 65.4%. The hand-made oracle: 75.0%. The memory Claude designed in episode
15: 95.0%, the ceiling for any memory on this stream.</p>""",
            "{fig0}",
            """<p>Scored by kind of question, each memory fixes one thing. Retrieval keeps unchanged rules (90%) but
recalls stale ones after a change (39%). A key makes changes clean (92%) but cannot combine rules. Only the designed
memory chains two rules and answers two-step questions (100%; every other memory 14% or less).</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Retention, adaptation and transfer are different abilities;
a good memory needs all three.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why could the oracle, which always shows the right current rules, not answer two-step "
                                   "questions?",
             "answer": "It shows the two rules separately; the 0.5B agent rarely multiplies through both. The designed "
                       "memory states the combined rate, so the agent does one multiplication.",
             "why": "Recall gives facts; using them still needs reasoning."},
        ],
    },
    {
        "title": "Recall is not action",
        "segment": (45.4, 72.0),
        "figures": [{"t": 63.3, "caption": "Right rule recalled vs questions answered right: the long context recalled it "
                                           "95% of the time and scored 28%; the designed memory 95% and 95%."},
                    {"t": 71.8, "caption": "Prompt tokens: 1,373 for the long context (28%), 96 for the designed memory "
                                           "(95%)."}],
        "body": [
            """<p>For every memory we also counted how often it put the right current rule in front of the agent. The
two do not track each other. The long context recalled the right rule 95% of the time and scored 27.5%: it was buried
among 1,500 tokens of other lessons. The designed memory recalled it 95% of the time too and scored 95.0%. Keyed facts
recalled it 85% of the time and scored 21.7% when all were shown, 65.4% when only the right one was.</p>""",
            "{fig0}",
            """<p>So judge a memory by what the agent does next, not by what it recalls. And more context is not more
memory: 1,373 prompt tokens bought 27.5%, 96 tokens bought 95.0%.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A memory is good if it changes the agent's next action for the
better; recall is only a means.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times more prompt tokens did the long context use than the designed memory "
                                    "(1,373 vs 96; whole number)?",
             "answer": "14.", "why": "1,373 / 96 ≈ 14.3.",
             "key": {"parts": [{"label": None, "value": 14, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "Beyond the benchmark, and across the series",
        "segment": (72.5, 104.8),
        "figures": [{"t": 84.6, "caption": "A memory that learns can overwrite and generalize (x13); memory in the weights "
                                           "forgets (x14: full 76%, LoRA 91%, sparse 98% kept)."},
                    {"t": 104.6, "caption": "Self-edits to weights: 25.5% → 26.0%; rewriting the harness: 25.5% → 95.5%; "
                                            "a designed memory: 7.1% → 95.0%."}],
        "body": [
            """<p>Two memories could not run on this benchmark. A memory that learns while it runs (episode 13, a toy)
overwrites changed facts and answers about keys it never stored, if the facts follow a rule. Memory in the weights
(episode 14) forgets: after new facts, full fine-tuning kept 76% of old knowledge, LoRA 91% and sparse updates 98%.</p>""",
            "{fig0}",
            """<p>Part 1 of the series asked whether a model can improve itself. Editing its own weights barely moved
held-out accuracy (episode 4: 25.5% → 26.0%, random edits 27.5%), while rewriting the harness around the model took it
to 95.5% (episode 8; a random menu reached 96.0%). Part 2 ends the same way: the large gains came from the system
around the small model, 7.1% → 95.0% with a designed memory.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>For a small model, improving what surrounds it (harness,
memory) paid off far more than changing its weights.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“In this series, the model's edits to its own weights beat random edits.”",
             "answer": "False.", "why": "Episode 4: self-edits 26.0% held-out, random edits 27.5%; both within noise of "
                                        "the 25.5% start.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Does memory make it better?",
        "segment": (105.3, 122.3),
        "figures": [{"t": 116.6, "caption": "Memory helps with structure, measured by what the agent does; the best memory "
                                            "did part of the thinking."},
                    {"t": 122.1, "caption": "Count both: did the memory show the right rule, and did the agent get it "
                                            "right?"}],
        "body": [
            """<p>Yes, memory makes the agent better: from 7% to 95%. But only memory with structure (keys, rules,
chains), and only when measured by what the agent does. The line between memory and agent blurs: the best memory
chained the rules and wrote out the sum, so part of the thinking moved into it. Caveats: one benchmark, one small
answering model, one seed per memory.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Measure memory by the agent's actions, and expect good
memory to take over part of the reasoning.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Recall vs action.",
             "code": """recall_ok = need <= rules_in(recalled)
acted_ok = read_number(reply) == answer""",
             "answer": "scoreboard.py computes the recall rate for every memory; compare it with overall accuracy.",
             "why": "Two numbers, one question: did memory help?"},
        ],
    },
]
