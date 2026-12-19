"""Study guide content for Train Your Own LLM, episode 12: Instruction Tuning.

Build:  python framework/study_guide.py train-llm t12
Every number comes from code/t12_instruction_tuning (eval_base.json, eval_sft1.json, eval_sft2.json, run_sft*.txt).
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 12",
    "title": "Instruction Tuning",
    "tagline": "Teaching a storyteller to take requests",
    "duration": "2:01",
    "intro": """<p>A pretrained model continues text; it does not follow requests. Instruction tuning trains it on
(request, answer) pairs in a fixed format, counting the loss only on the answer. We made 20,000 requests of the form
“Write a story that uses the words: …” from the stories themselves. The first attempt learned the format but not the
task (14% → 21% of requested words used); a second with three times the learning rate and three passes reached 31%, and
all three words in 12 of 300 stories.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 6 and 9; the How LLMs Work episode on chat
models. Code: <code>code/t12_instruction_tuning</code> (about 1.5 hours per attempt).</div>""",
}

CONCEPTS = [
    {
        "title": "A format, data, and a masked loss",
        "segment": (7.7, 51.2),
        "figures": [{"t": 19.0, "caption": "The base model, asked for coal, black and whistle, writes about a magic "
                                           "passport."},
                    {"t": 29.0, "caption": "The format: <eot> Instruction: … Story: … <eot>."},
                    {"t": 41.0, "caption": "Requests made from the stories themselves: every request can be met."},
                    {"t": 50.5, "caption": "Loss only on the answer tokens (mask 1); none on the prompt (mask 0)."}],
        "body": [
            """<p>A pretrained model has only learned to continue text. Asked “Write a story that uses the words: coal,
black, whistle.”, our base model drifts into a story about a magic passport. To make it follow requests we fine-tune it
on examples in a fixed format: an end-of-text token, “Instruction:”, the request, a new line, “Story:”, the answer, and
an end-of-text token that teaches it where to stop.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>We have no human-written requests, so we built 20,000 from the stories: take three uncommon content words
of a story (not among the 150 commonest words, not names) and write the request this story fulfils. Training then
works exactly as in pretraining, with one change: a mask that is 0 on the prompt and 1 on the answer, so the loss is
averaged over answer tokens only. The model learns to answer requests, not to write them.</p>""",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>Instruction tuning = ordinary next-token training on
(request, answer) pairs, with the loss masked to the answer.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A prompt is 25 tokens and its answer 175 tokens. What share of the tokens counts in "
                                    "the masked loss? (percent, one decimal)",
             "answer": "87.5%.", "why": "175 / 200 = 0.875.",
             "key": {"parts": [{"label": None, "value": 87.5, "tol": 0.05, "unit": "%"}]}},
            {"kind": "tf", "q": "“Without the mask, the model would also be trained to generate instructions.”",
             "answer": "True.", "why": "The prompt tokens would be prediction targets too.", "key": {"value": True}},
        ],
    },
    {
        "title": "Two attempts",
        "segment": (51.2, 93.5),
        "figures": [{"t": 70.5, "caption": "Attempt 1 (one pass, lr 1e-4): 14% → 21% of words; all three still 1 of "
                                           "300."},
                    {"t": 79.5, "caption": "Attempt 2 (3× lr, three passes): 31%; all three in 12 of 300."},
                    {"t": 92.5, "caption": "The same request, three models: 0, 2 and 3 of the words."}],
        "body": [
            """<p>On 300 new requests, the base model (never shown the format) uses 14.4% of the requested words, mostly
because common story words turn up anyway, and all three in one story. The first attempt, 1,250 steps of batch 16 (one
pass over the data) at a peak learning rate of 10⁻⁴, reached 20.6% and still one story with all three: it learned the
format and the story length, not the task.</p>""",
            '{fig0}',
            """<p>The second attempt used three times the learning rate and three times the steps: 31.0% of words, and all
three in 12 stories (4%). Its training loss fell to about 0.8 in the third pass, partly by memorising stories it had
seen; the test requests are new, so the scores are not inflated by that.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>When fine-tuning barely moves a behaviour, check the
learning rate and the amount of training before concluding the model cannot do it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many examples does attempt 2 see in total (3,750 steps × batch 16)?",
             "answer": "60,000.", "why": "3,750 × 16 = 60,000, three times the 20,000 examples.",
             "key": {"parts": [{"label": None, "value": 60000, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "Attempt 2 got all three words in 4.0% of 300 stories. How many stories is that?",
             "answer": "12.", "why": "0.04 × 300 = 12.",
             "key": {"parts": [{"label": None, "value": 12, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Why obeying is hard to learn",
        "segment": (93.5, 112.4),
        "figures": [{"t": 104.5, "caption": "Three requested words among ~170 answer tokens."},
                    {"t": 111.5, "caption": "The mask and the masked average in code."}],
        "body": [
            """<p>A requested word is a token or two in an answer of about 173 tokens. Almost all of the loss rewards
telling a plausible story, which the base model already does well; only a sliver rewards using the three words. The
gradient towards obeying is therefore small, and a small model needs many examples to pick it up.</p>""",
            '{fig0}',
            """<p>In code, the change from pretraining is two lines: build the mask with the example, and average the
per-token loss only where the mask is 1.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Supervised fine-tuning shows the model whole good answers;
when the behaviour you want is a small part of each answer, the learning signal for it is weak. Episode 13 rewards it
directly.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "If three requested words take 4 tokens of a 173-token answer, what share of the "
                                    "answer tokens are they? (percent, one decimal)",
             "answer": "2.3%.", "why": "4 / 173 = 0.023.",
             "key": {"parts": [{"label": None, "value": 2.3, "tol": 0.05, "unit": "%"}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Mask the loss to the answer.",
             "code": """p = [eot] + tk.encode(f"Instruction: {prompt}\\nStory:").ids
r = tk.encode(" " + response).ids + [eot]
ids, mask = p + r, [0] * len(p) + [1] * len(r)
ll = F.cross_entropy(logits, targets, reduction="none")
loss = (ll * mask).sum() / mask.sum()""",
             "answer": "finetune.py: attempt 2 reaches 31.0% of requested words, 12 of 300 with all three.",
             "why": "The mask must be shifted like the targets: position i predicts token i + 1."},
        ],
    },
]
