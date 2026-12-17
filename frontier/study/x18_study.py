"""Study guide content for The Frontier: Self-Improvement and Memory, episode 18: Ask Twice.

Build:  python framework/study_guide.py frontier x18
Paper numbers: arXiv 2612.10980 (7 Dec 2026). Our numbers: code/x18_ask_twice (echo.py, bigger.py; 15 and 17 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 18",
    "title": "Ask Twice",
    "tagline": "Why repeating the question helps, and when it doesn't",
    "duration": "2:09",
    "intro": """<p>Echo Distillation (7 Dec 2026) uses a strange trick: some models answer better when the question is
written twice. A student trained on those answers, but shown the question once, keeps much of the gain, without any
correct labels. We tested it on a list task: on a 0.5-billion-parameter model the trick hurts (and distilling it hurts
more); on a 4-billion-parameter model it lifts accuracy from 34% to 88%. Writing the question once but before the list
recovers most of that, which points to the reason: models read left to right.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 17 of this series and How LLMs Work on attention.
Code: <code>code/x18_ask_twice</code> (PyTorch, transformers; 1–2 hours per script on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Echo Distillation",
        "segment": (7.7, 41.3),
        "figures": [{"t": 19.5, "caption": "The trick: the same question written twice."},
                    {"t": 40.5, "caption": "The paper's list task (Qwen3.5-4B): base 22.5%, control student 23.0%, Echo "
                                           "student 33.8%."}],
        "body": [
            """<p>In Özcan's <i>Echo Distillation</i> (arXiv 2612.10980, 7 Dec 2026, a preprint), a frozen
<b>teacher</b> answers each training question with the user message written twice, separated by a blank line. A
<b>student</b>, starting from the same model, is trained (with LoRA) on those answers, but its prompt contains the
message only once, in training and in testing. A <b>control</b> student is trained the same way on the teacher's
answers to the single-copy prompt. No correct answers are used.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On the paper's NameIndex list task with Qwen3.5-4B: base model 22.51%, the frozen model with the doubled
prompt 30.71%, control student 23.01%, Echo student 33.82%, i.e. +10.81 points over control. It also reports gains on
arithmetic word problems (for example SVAMP 56.5% → 67.2%), but no clear gain on standard GSM8K.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Distil a prompt trick into the weights: train the
single-prompt model on the answers it gives to the better prompt.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In the paper, the Echo student scored 33.82% and the control student 23.01%. What is "
                                    "the difference in points? (two decimals)",
             "answer": "10.81.", "why": "33.82 − 23.01.",
             "key": {"parts": [{"label": None, "value": 10.81, "tol": 0.01, "unit": None}]}},
            {"kind": "mc", "q": "What does the Echo student see in its prompt?",
             "options": ["The message twice", "The message once", "The message and the correct answer", "Nothing"],
             "answer": "B.", "why": "Only the teacher sees the doubled message.", "key": {"choice": 1}},
        ],
    },
    {
        "title": "When it fails, and when it works",
        "segment": (41.3, 77.8),
        "figures": [{"t": 54.5, "caption": "Qwen2.5-0.5B: question once 12.7%, written twice 9.7%."},
                    {"t": 69.0, "caption": "0.5B students: Echo 2.7%, control 13.3%."},
                    {"t": 77.0, "caption": "Qwen3-4B: question once 33.7%, written twice 88.0%."}],
        "body": [
            """<p>Our task: a list of 20 names, then "At which position (1-20) is NAME in the list?", 300 test lists. On
Qwen2.5-0.5B-Instruct the doubled prompt makes the frozen model <i>worse</i> (12.7% → 9.7%). We distilled anyway: the
Echo student scored 2.7%, the control student 13.3%. Training on worse answers gives a worse student; the method needs a
teacher that actually benefits from the repetition.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On Qwen3-4B (thinking off), the same 300 lists: 33.7% with the question once, 88.0% with the message
written twice. (Our 4B students were not trained: too slow on our CPU. Our task differs from the paper's NameIndex, so
the sizes are not comparable.)</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Whether repetition helps depends on the model; check the
teacher's gain before distilling it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many points did writing the message twice add for Qwen3-4B? (one decimal)",
             "answer": "54.3.", "why": "88.0 − 33.7.",
             "key": {"parts": [{"label": None, "value": 54.3, "tol": 0.05, "unit": None}]}},
            {"kind": "tf", "q": "“On the 0.5B model, the Echo student beat the control student.”",
             "answer": "False.", "why": "2.7% vs 13.3%.", "key": {"value": False}},
        ],
    },
    {
        "title": "Why it works: reading left to right",
        "segment": (77.8, 129.4),
        "figures": [{"t": 96.0, "caption": "Each word can only look back: while reading the list, the model doesn't yet "
                                           "know the question. Question first, once: 75.3%."},
                    {"t": 109.5, "caption": "Lessons: it depends on the model and the layout; ask the question first; "
                                            "check the teacher's gain."},
                    {"t": 119.5, "caption": "Echo distillation in three lines."}],
        "body": [
            """<p>A language model processes text left to right, and in a causal transformer each token can only attend
to earlier tokens. With one copy (list, then question), the model builds its representation of the list before it
knows which name matters. In the second copy of a doubled prompt, every token of the list can look back at the
question in the first copy. A direct test: write the message once with the question placed before the list. Qwen3-4B
then scores 75.3%, most of the gain of the doubled prompt (88.0%) at half the length.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>So the trick depends on the model and on how the prompt is laid out, and sometimes the cheapest fix is
to put the question first. This is our test, on our task; the paper itself leaves the mechanism open.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Repeating the prompt lets the model read the content again
already knowing the question; putting the question first does most of the same job.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of the doubled prompt's gain (33.7% → 88.0%) does the question-first "
                                    "prompt (75.3%) recover, in percent? (nearest whole number)",
             "answer": "About 77%.", "why": "(75.3 − 33.7) / (88.0 − 33.7) = 41.6 / 54.3 = 0.766.",
             "key": {"parts": [{"label": None, "value": 77, "tol": 1, "unit": "%"}]}},
            {"kind": "short", "q": "Why can putting the question before a long document help a left-to-right model?",
             "answer": "Every token of the document can then attend back to the question, so the model reads the "
                       "document already knowing what to look for.", "why": "Causal attention only looks back."},
            {"kind": "code", "q": "<b>Try it yourself.</b> The three prompts we compared.",
             "code": """once = msg
twice = msg + "\\n\\n" + msg
names, question = msg.split("\\n")
question_first = question + "\\n" + names""",
             "answer": "bigger.py: 33.7%, 88.0% and 75.3% for Qwen3-4B.",
             "why": "Same content, different order and repetition."},
        ],
    },
]
