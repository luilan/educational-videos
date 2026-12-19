"""Study guide content for Train Your Own LLM, episode 13: Preference Tuning.

Build:  python framework/study_guide.py train-llm t13
Every number comes from code/t13_preference_tuning (pairs.jsonl, dpo_log.json, eval_dpo.json) and
code/t12_instruction_tuning/eval_sft2.json.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 13",
    "title": "Preference Tuning",
    "tagline": "Not the right answer: the better one",
    "duration": "2:04",
    "intro": """<p>Instead of showing the model a good answer, preference tuning shows it which of two of its own answers
is better. The instruction-tuned model wrote 8 stories for each of 1,000 new requests; a simple rule (how many
requested words are used) picked the best and the worst, giving 993 pairs. Five minutes of DPO raised the share of
requested words from 31% to 42%, and stories with all three from 12 to 25 of 300, with stories of the same length.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 12; the RL for LLMs series covers DPO and its
relatives in depth. Code: <code>code/t13_preference_tuning</code> (about 50 minutes).</div>""",
}

CONCEPTS = [
    {
        "title": "Pairs from the model's own answers",
        "segment": (7.7, 39.5),
        "figures": [{"t": 30.5, "caption": "8 stories per request, scored by a rule; the best is chosen, the worst "
                                           "rejected."},
                    {"t": 38.5, "caption": "993 pairs; most are 2 words against 0."}],
        "body": [
            """<p>Supervised fine-tuning teaches from whole good answers, so the signal for a small part of each answer is
weak (episode 12). Preference data gives a sharper signal: two answers to the same request that differ mainly in what
we care about. We let the instruction-tuned model write 8 stories for each of 1,000 new requests (temperature 1.0) and
scored each by how many of the 3 requested words it uses. The best and the worst became a (chosen, rejected) pair
whenever they differed.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>993 of the 1,000 requests gave a pair: 530 were 2 words against 0, 209 were 1 against 0, 153 were 3
against 0. No human labelled anything; with a rule as judge, this is the cheapest kind of preference data.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Preference data compares answers to the same prompt, so
everything they share cancels and the difference carries the signal.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many stories did the model write to build the pairs?",
             "answer": "8,000.", "why": "1,000 requests × 8 stories.",
             "key": {"parts": [{"label": None, "value": 8000, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "What share of the 993 pairs had a chosen story with all three words? (percent, "
                                    "nearest whole number)",
             "answer": "20%.", "why": "(153 + 48 + 1) / 993 = 0.203.",
             "key": {"parts": [{"label": None, "value": 20, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "DPO and its leash",
        "segment": (39.5, 75.6),
        "figures": [{"t": 49.0, "caption": "Chosen more likely, rejected less likely, measured against a frozen "
                                           "copy."},
                    {"t": 62.5, "caption": "The frozen reference is the leash; β sets how much movement counts."},
                    {"t": 75.0, "caption": "One pass, 125 steps: the margin rises and the model prefers the chosen "
                                           "story in ~72% of pairs."}],
        "body": [
            """<p>Direct Preference Optimisation turns pairs into a loss without a separate reward model or
reinforcement learning. For each pair, compare how much the tuned model π has raised the log-probability of the chosen
story c relative to a frozen reference π_ref (the starting model), against the same for the rejected story r:</p>
<p>z = β [(log π(c) − log π_ref(c)) − (log π(r) − log π_ref(r))],  loss = −log σ(z).</p>""",
            '{fig0}',
            """<p>Because only changes relative to the reference count, the model is rewarded for shifting its preferences,
not for rewriting everything; β (0.1 here) scales how strongly each unit of change counts. At the start z = 0 and the
loss is ln 2 = 0.693. Over one pass (125 steps of 8 pairs, about 5 minutes) the average margin rose from about 0.01 to
0.12, and the share of training pairs with z > 0 from about 55% to 72%.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>DPO = a logistic loss on how much more the model has learned
to prefer the chosen answer than the reference did.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What is the DPO loss of a pair with z = 0? (three decimals)",
             "answer": "0.693.", "why": "−log σ(0) = −log 0.5 = ln 2.",
             "key": {"parts": [{"label": None, "value": 0.693, "tol": 0.0005, "unit": None}]}},
            {"kind": "number", "q": "With β = 0.1, the model raised log π(c) − log π_ref(c) by 1.0 and lowered log π(r) "
                                    "− log π_ref(r) by 0.2. What is z? (two decimals)",
             "answer": "0.12.", "why": "0.1 × (1.0 − (−0.2)) = 0.12.",
             "key": {"parts": [{"label": None, "value": 0.12, "tol": 0.005, "unit": None}]}},
        ],
    },
    {
        "title": "Results, and measuring what you optimise",
        "segment": (75.6, 116.4),
        "figures": [{"t": 84.0, "caption": "Requested words 31% → 42%; all three 12 → 25 of 300."},
                    {"t": 94.5, "caption": "Still a story, same length (138 → 139 words)."},
                    {"t": 109.0, "caption": "113 requests better, 44 worse, 143 unchanged."},
                    {"t": 115.5, "caption": "The DPO loss in code."}],
        "body": [
            """<p>On the 300 test requests of episode 12, the DPO model uses 41.6% of the requested words (from 31.0%)
and all three in 25 stories (from 12). The stories stay ordinary stories of the same length.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Here the judge that built the pairs and the test measure the same thing. That is the situation where a
model can learn to game the measure, for example by listing the words, so we read the samples. Per request the change
is noisy: 113 better, 44 worse, 143 unchanged.</p>""",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>When the reward and the evaluation coincide, check outputs by
hand or with an independent measure.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“DPO needs a separately trained reward model.”",
             "answer": "False.", "why": "It uses the pairs directly; the reference model only anchors the changes.",
             "key": {"value": False}},
            {"kind": "code", "q": "<b>Try it yourself.</b> The DPO loss for one pair.",
             "code": """pc, pr = logp(policy, chosen), logp(policy, rejected)
with torch.no_grad():
    rc, rr = logp(ref, chosen), logp(ref, rejected)
z = beta * ((pc - rc) - (pr - rr))
loss = -F.logsigmoid(z)""",
             "answer": "dpo.py: 993 pairs, one pass; requested words 31.0% → 41.6%.",
             "why": "Sum log-probabilities over the answer tokens only, as in the masked loss of episode 12."},
        ],
    },
]
