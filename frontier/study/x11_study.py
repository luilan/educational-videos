"""Study guide content for The Frontier: Self-Improvement and Memory, episode 11: Memory by Retrieval.

Build:  python framework/study_guide.py frontier x11
Every number comes from code/x11_memory_by_retrieval (retrieval.py, 2026-12-02) and episode 10.
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 11",
    "title": "Memory by Retrieval",
    "tagline": "Don't keep the latest lines. Find the right ones",
    "duration": "2:05",
    "intro": """<p>Episode 10 showed that a small model needs the right lines, not more lines. <b>Retrieval</b> is the
standard way to find them: store every lesson as an embedding vector and, before each question, recall the most
similar ones. On our benchmark retrieval nearly matches the oracle on retention with a tenth of the long context's
tokens. But after the rules change it keeps recalling the old ones, and fixing that with a recency bonus costs
retention. Similar is not the same as current.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 10 of this series (the benchmark and agent);
LLMs in Practice on embeddings and RAG. Code: <code>code/x11_memory_by_retrieval</code> (Python with PyTorch and
transformers; about 2 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Retrieval memory",
        "segment": (7.7, 35.8),
        "figures": [{"t": 21.1, "caption": "Instead of everything, recall the few lessons closest to the question."},
                    {"t": 35.6, "caption": "Each lesson becomes 384 numbers (all-MiniLM-L6-v2); the question is embedded "
                                           "the same way; the three most similar directions are recalled."}],
        "body": [
            """<p>A <b>retrieval memory</b> stores every lesson and, before each question, recalls only the few most
relevant ones. Relevance is measured with <b>embeddings</b>: a small sentence model (all-MiniLM-L6-v2) turns any text
into 384 numbers, scaled to length 1, so that texts with similar meaning point in similar directions.</p>""",
            "{fig0}",
            """<p>Every feedback line is embedded and stored. Before a question, the question is embedded too, its
cosine similarity with every stored vector is computed (a dot product, since all vectors have length 1), and the
three most similar lessons are put before the question, in the order they happened.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Retrieval recalls the lessons whose embeddings point the same
way as the question's.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why is cosine similarity a dot product here?",
             "answer": "All vectors are scaled to length 1, and the cosine of the angle between two unit vectors equals "
                       "their dot product.",
             "why": "cos θ = a·b / (|a||b|) with |a| = |b| = 1."},
        ],
    },
    {
        "title": "Retention, at a tenth of the tokens",
        "segment": (36.3, 49.8),
        "figures": [{"t": 49.6, "caption": "Retrieve 3: retention 90% (oracle 91%), overall 62.9% (long context 27.5%), "
                                           "140 prompt tokens (long context 1,373)."}],
        "body": [
            """<p>With three recalled lessons, <b>retention</b> rises to 90.4%, almost the oracle's 91.1% and far above
the long context's 34.9%. Overall accuracy is 62.9%, against 27.5% for the long context, with 140 prompt tokens per
question instead of 1,373: about a tenth. The right three lines beat fifteen hundred tokens of everything.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Selecting a few relevant lessons beats a long context, in
accuracy and in cost.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times fewer prompt tokens did retrieve-3 use than the long context (1,373 vs "
                                    "140; 1 decimal)?",
             "answer": "9.8.", "why": "1,373 / 140 ≈ 9.8.",
             "key": {"parts": [{"label": None, "value": 9.8, "tol": 0.1, "unit": None}]}},
        ],
    },
    {
        "title": "Stale memories",
        "segment": (50.3, 84.3),
        "figures": [{"t": 61.7, "caption": "Adaptation 39%: after the change the most similar lessons are the old ones; an "
                                           "out-of-date rate was recalled in 94% of those questions."},
                    {"t": 74.3, "caption": "Task 151: retrieval recalls the same question with the old answer (42) and "
                                           "the agent copies it; right: 28."},
                    {"t": 84.1, "caption": "Recalling 8 lines: the right rule is there more often (86% vs 77%) but so are "
                                           "old ones; overall 55%."}],
        "body": [
            """<p><b>Adaptation</b> is only 38.9%. After three rates change at question 120, the stored lessons about
those rules are mostly old ones, and they are just as similar to the question as the new ones, often more (the same
question may have been asked before). In 94% of adaptation questions the recalled lines contained an out-of-date
rate.</p>""",
            "{fig0}",
            """<p>Task 151, “How many crinths is 7 crints?”: the new rate is 4, so the answer is 28. Retrieval brings
back the identical question from before the change, with the old answer 42, and the agent copies it.</p>""",
            "{fig1}",
            """<p>Recalling more lines (k = 8) makes the right rule present more often (86% of questions against 77%),
but more old lines come too (stale in 100% of adaptation questions), and overall accuracy falls to 55.0%.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Retrieval ranks by similarity, so after a change it recalls
the past as readily as the present.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Recalling more lines always helps, because the right line is more likely to be "
                                "included.”",
             "answer": "False.", "why": "With k = 8 the right line was there more often, but accuracy fell from 62.9% to "
                                        "55.0%: more lines brought more stale and distracting ones.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "A recency bonus, and its price",
        "segment": (84.8, 115.8),
        "figures": [{"t": 99.2, "caption": "Score = similarity + 0.5 × recency: stale recalls 94% → 17%, adaptation 39% → "
                                           "58%, retention 90% → 77%."},
                    {"t": 109.8, "caption": "Retrieval finds the right lines but not which ones are still true: similar ≠ "
                                            "current."},
                    {"t": 115.6, "caption": "In code: embed the question, compare with every stored lesson, recall the top "
                                            "three."}],
        "body": [
            """<p>Adding a recency bonus (similarity + 0.5 × position, from 0 for the oldest lesson to 1 for the newest)
cuts stale recalls from 94% to 17% and raises adaptation from 38.9% to 58.3%. But retention falls from 90.4% to
77.4%: recent but less relevant lessons now push out older ones about rules that never changed. One number cannot
encode both “relevant” and “still true”.</p>""",
            "{fig0}",
            """<p>So retrieval finds the right lines but does not know which ones are still true. A memory needs a way to
<b>update</b>, to replace an old rule when a new one arrives, not just to look things up. The next episode gives that
job to the agent itself.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Similarity finds relevant memories; keeping them current
needs a separate mechanism.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Top-k retrieval.",
             "code": """q = embed(question)                   # 384 numbers
sims = stored_vectors @ q             # cosine similarity
recalled = [lessons[i] for i in sims.topk(3).indices]""",
             "answer": "retrieval.py runs k = 3, k = 8 and the recency bonus; try a bonus of 0.2.",
             "why": "Three lines give the classic retrieval memory."},
        ],
    },
]
