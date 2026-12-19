"""Study guide content for Train Your Own LLM, episode 9: The Big Run.

Build:  python framework/study_guide.py train-llm t09
Every number comes from code/t09_big_run/run_big.json, code/t08_scaling/fit.json or the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 9",
    "title": "The Big Run",
    "tagline": "A day of training in two minutes",
    "duration": "2:18",
    "intro": """<p>The 22.5-million-parameter model chosen in episode 8 trains for a whole day: 62,000 steps, 254 million
tokens. Test loss falls from 8.44 to 1.36 and is still falling at the end; the sample stories go from word salad to
steady, simple tales. The scaling law of episode 8 had predicted 1.06: extrapolating far beyond your measurements is
optimistic.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 6 and 8. Code: <code>code/t09_big_run</code>
(about 25 hours with 8 threads).</div>""",
}

CONCEPTS = [
    {
        "title": "Running for a day",
        "segment": (7.7, 52.1),
        "figures": [{"t": 34.0, "caption": "254M tokens; 1,000 warmup steps, cosine decay; a checkpoint every 1,000 "
                                           "steps."},
                    {"t": 51.0, "caption": "1.39 s per step alone on the machine, 2.29 s while other jobs ran."}],
        "body": [
            """<p>The run is 62,000 steps of 16 × 256 = 4,096 tokens: 253,952,000 tokens, 47% of our 546 million
training tokens and about 11 tokens per parameter. The learning rate warms up over 1,000 steps to 6 × 10⁻⁴, then
follows a cosine down to 10% of that. It took 89,958 seconds, just over 25 hours.</p>""",
            """<p>A day-long job will meet a reboot, an out-of-memory kill or a mistake sooner or later. Every 1,000 steps
(about 23 minutes) the run saves a checkpoint, and rerunning the same command resumes from it, so a crash costs at most
one interval.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Watch the run while it goes: test loss every 1,000 steps, a sample every 5,000, and the speed. With the
machine to itself a step took 1.39 s (median, about 2,950 tokens per second); during the first 2,000 steps, while other
jobs shared the CPU, 2.17–2.29 s. At that pace the whole run would have taken about 39 hours instead of 25.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Long runs need checkpoints and monitoring, and a machine of
their own.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many tokens per parameter does the run see: 253.95M tokens for 22.48M "
                                    "parameters? (one decimal)",
             "answer": "11.3.", "why": "253.95 / 22.48 = 11.30.",
             "key": {"parts": [{"label": None, "value": 11.3, "tol": 0.05, "unit": None}]}},
            {"kind": "number", "q": "At 1.39 s per step, how many minutes does one checkpoint interval of 1,000 steps "
                                    "take? (nearest whole number)",
             "answer": "About 23.", "why": "1,390 s / 60 = 23.2 minutes.",
             "key": {"parts": [{"label": None, "value": 23, "tol": 0.5, "unit": None}]}},
            {"kind": "tf", "q": "“To resume exactly, saving the model weights is enough.”",
             "answer": "False.", "why": "The optimiser state (AdamW's moving averages), the step and the random state "
                                       "must be saved too, or the run restarts with a different learning rate and "
                                       "fresh momentum.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "What the curve and the samples show",
        "segment": (52.1, 94.4),
        "figures": [{"t": 65.0, "caption": "Test loss: 8.44 → 1.93 (5k) → 1.63 (20k) → 1.36 (62k), still falling."},
                    {"t": 78.5, "caption": "Step 0: word salad. Step 5,000: a simple, coherent story."},
                    {"t": 93.5, "caption": "Steps 45,000 and 62,000: longer and steadier, but a bunny and a bear are "
                                           "both named Ben."}],
        "body": [
            """<p>Test loss drops fast at first and then slowly: 8.44 at step 0, 1.93 after 5,000 steps, 1.77 at 10,000,
1.63 at 20,000, 1.46 at 40,000 and 1.36 at the end. Over the last 10,000 steps it still fell by 0.04, so more data
would still help; the final 2,000 steps, at the bottom of the learning-rate schedule, moved it by less than 0.01.</p>""",
            '{fig0}',
            """<p>Samples (prompt “Once upon a time”, temperature 0.8) tell the same story. Step 0 is random pieces of
words. By step 5,000 the model writes a grammatical little story with a named character. Later samples are longer and
keep the scene going, but still slip: at step 45,000 a little bunny named Ben has a friend, a big bear named Ben.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Loss numbers and samples complement each other: one is
precise, the other shows what the numbers mean.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "By how much did test loss fall between step 5,000 (1.925) and the end (1.360)? "
                                    "(two decimals)",
             "answer": "0.57.", "why": "1.925 − 1.360 = 0.565, about 0.57.",
             "key": {"parts": [{"label": None, "value": 0.57, "tol": 0.006, "unit": None}]}},
            {"kind": "tf", "q": "“A loss curve that is still falling at the end means the learning rate was too "
                                "low.”",
             "answer": "False.", "why": "It means the model can still learn from more data; here the schedule simply "
                                       "ran out after 47% of the data.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Prediction versus reality",
        "segment": (94.4, 129.2),
        "figures": [{"t": 118.5, "caption": "Episode 6 (44 minutes): 2.11. This run (one day): 1.36. Predicted by "
                                            "episode 8's law: 1.06."},
                    {"t": 128.5, "caption": "Checkpoint and resume in code."}],
        "body": [
            """<p>The 44-minute run of episode 6 (12.3M parameters, 12.3M tokens) ended at 2.11; a day of training
reached 1.36. The scaling law of episode 8, L = 0.113 + 247/N^0.368 + 412/D^0.352, predicted 1.06 for N = 22.48M and
D = 254M. The law was fitted on runs of at most 16.4M tokens, so this prediction extrapolated about 15× in data, and it
was 0.30 too optimistic. Its floor E was already poorly determined by nine points.</p>""",
            '{fig0}',
            """<p>In code, a checkpoint holds everything needed to continue exactly: the weights, the optimiser state, the
random-number state and the step. On restart, load them and carry on from that step.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Use a scaling law to choose between options, not to promise
a number far outside the data it was fitted on.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times more tokens did the big run see than the largest fitted run "
                                    "(16.4M)? (one decimal)",
             "answer": "15.5.", "why": "253.95 / 16.38 = 15.50.",
             "key": {"parts": [{"label": None, "value": 15.5, "tol": 0.05, "unit": None}]}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Save and resume a training run.",
             "code": """if step % 1000 == 0:
    torch.save({"model": m.state_dict(), "opt": opt.state_dict(),
                "rng": rng.bit_generator.state, "step": step}, "checkpoint.pt")
ck = torch.load("checkpoint.pt")
m.load_state_dict(ck["model"]); opt.load_state_dict(ck["opt"])
start = ck["step"]""",
             "answer": "train.py --ckpt checkpoint.pt --ckpt-every 1000 --resume: a stopped run continues from the "
                       "last saved step.",
             "why": "train.py also saves the loss log and elapsed time, so the curve stays complete."},
        ],
    },
]
