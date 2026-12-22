"""Study guide content for The Frontier, episode 21: Learn or Forget.

Build:  python framework/study_guide.py frontier x21
Paper numbers: arXiv 2610.25858 (19 Oct 2026), Table 1 and sections 4.2-4.4. Our numbers: code/x21_learn_or_forget (22 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 21",
    "title": "Learn or Forget",
    "tagline": "Agents that rewrite their own instructions",
    "duration": "2:25",
    "intro": """<p>An agent can improve while its weights stay frozen: it rewrites its own instructions, or stores past tasks and looks
them up. A paper from October 2026 tested what happens when the work changes. The methods that learned the current task best also lost the
most on the others. In our small test, a rewritten page of notes ended at 67% over three offices; one extra sentence to the writer raised
that to 96%.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 8 (rewriting the harness), 11 (retrieval) and 12 (managed notes)
of this series help. Code and all answers: <code>code/x21_learn_or_forget</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Plasticity and stability",
        "segment": (7.5, 59.6),
        "figures": [{"t": 46.5, "caption": "Average over four streams. Green: gain on the current task. "
                                           "Red: loss on other tasks."},
                    {"t": 58.9, "caption": "Left: old rules are squeezed out of a shared prompt. Right: look-alike tasks that need "
                                           "opposite behaviour."}],
        "body": [
            """<p><b>The test.</b> Chen and others (arXiv 2610.25858, 19 October 2026, a preprint) give an agent tasks in blocks of 50:
first one kind, then another. The model, Gemini 3.6 Flash, never changes; only its prompt, memory or code does. After every block, all
kinds of tasks are tested on held-out examples. A[t, k] is the accuracy on kind k after t tasks, and B[k] is the accuracy before any
learning.</p>""",
            """<ul><li><b>Plasticity</b>: how much a kind gained by the end of its own block, A[end of block k, k] − B[k].</li>
<li><b>Stability</b>: minus the losses outside its block. <i>Interference</i> is a drop below B[k] before its block starts.
<i>Forgetting</i> is the drop from the end of its block to the end of the stream.</li></ul>""",
            """<p><b>The trade-off.</b> GEPA, which rewrites one shared prompt, had plasticity +6.2 and stability −4.3 points.
ReasoningBank, which looks up the most similar past task, had +3.3 and −1.9. Meta-Harness, which also edits files and code, had +2.2 and
−2.1. Over the 12 pairs of method and stream, the correlation was −0.72. On average, all three still
ended above the start: +3.7, +2.5 and +1.4.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Why.</b> In a shared prompt, new rules push out old ones: in one stream, the first kind's share of the prompt fell from
100% to 40.5% and then 14.7%. Looking up similar tasks avoids this when the kinds are far apart. It fails when two kinds look alike but
need opposite behaviour, such as asking the user or acting at once. At the end, 52% of the lookups for the first kind brought back an example of the second.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A frozen model can still forget, because its knowledge of the job is in the
prompt or the memory. One average score hides this.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A task kind starts at 50%. It is at 47% before its block, 62% at the end of its block, and 55% at the "
                                    "end of the stream. What is its plasticity, in points?",
             "answer": "12.", "why": "62 − 50 = 12.", "key": {"parts": [{"label": None, "value": 12, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "For the same task kind (one test before its block), what is its stability, in points? Use a minus sign.",
             "answer": "−10.", "why": "Interference is 50 − 47 = 3 and forgetting is 62 − 55 = 7. Together −10.",
             "key": {"parts": [{"label": None, "value": -10, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Our test: a page of notes",
        "segment": (59.6, 102.2),
        "figures": [{"t": 84.8, "caption": "Rows: when we tested. Columns: which office. 10 runs, 6 questions per office."},
                    {"t": 101.4, "caption": "The same, after one more sentence to the writer."}],
        "body": [
            """<p><b>Setup.</b> Claude Haiku 5.5 works for three offices, one after another. Each has its own six made-up conversion rates,
but the questions look the same: “North office. How many blems is 7 glorps?” After each task the agent is told the right answer. After
every 6 tasks, the model rewrites its page of notes, with at most 100 words. All 18 rates fit.</p>""",
            """<p><b>Two ways to fail.</b> Right after its own block, an office scored 92% on average. At the end, the first office was at 42%:
its rates were still on the page in 4 of 10 runs. In one run the opposite happened. The notes kept the old rates, said to “flag the
conflict”, and added “Never adjust factors to fit”. So that run never learned the third office. Forgetting everything old and refusing
everything new are the two ends of the same trade-off.</p>""",
            """<p><b>One sentence.</b> We then told the writer: “All offices will come back later, so keep every rule that is still true for
its office.” The final score over the three offices rose from 67% to 96%, and what the agent learned in each block didn't suffer (95%).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>If the writer of the notes sees only today's tasks, dropping old rules looks like
tidying up. Tell it what must survive.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "At the end, the rewritten notes scored 42% (north), 70% (south) and 90% (east). What is the average? "
                                    "(nearest whole percent)",
             "answer": "67%.", "why": "(42 + 70 + 90) / 3 = 67.3.", "key": {"parts": [{"label": None, "value": 67, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“The first office was forgotten because its rates didn't fit in the 100 words.”",
             "answer": "False.", "why": "All 18 rates fit, and some runs kept them all. The writer dropped them.", "key": {"value": False}},
        ],
    },
    {
        "title": "Looking up, and what to do",
        "segment": (102.2, 142.0),
        "figures": [{"t": 112.7, "caption": "A real mistake: the same question, from another office."}],
        "body": [
            """<p><b>Lookup.</b> Instead of notes, we stored every task and recalled the most similar one (sentence embeddings, as in episode
11). The final score was 88%. In all 21 wrong answers out of 180, the recalled line came from another office. In 18 of them, it was
the same question with only another office name, so the embedding found it very similar. When we searched only the lines of the same office, the score was
99%.</p>""",
            '{fig0}',
            """<p><b>What to do in your own agent.</b></p><ul><li>Tell the writer what must be kept, and that old work can return.</li>
<li>Store where each rule applies (customer, project, tool version) as a field, and filter on it before you compare similarity.</li>
<li>Keep a small test for every kind of work, and run all of them after each change to the prompt or the memory.</li></ul>""",
            """<p><b>Limits.</b> One model, one kind of task, rules that fit on a page, and an office name in every question. Our extra sentence
gives the writer information that the paper's methods don't get. In real work, nobody announces that the task has changed, and finding
that out is the hard part. So this doesn't show that the paper's problem is solved.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Similar isn't the same as applicable. A label can separate what similarity
can't.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With plain lookup, 21 of 180 answers were wrong at the end. What percentage was right? (nearest whole "
                                    "percent)",
             "answer": "88%.", "why": "159 / 180 = 0.883.", "key": {"parts": [{"label": None, "value": 88, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“Testing only the newest task after each update is enough to notice forgetting.”",
             "answer": "False.", "why": "The newest task usually looks good. Forgetting shows only on the older ones.", "key": {"value": False}},
        ],
    },
]
