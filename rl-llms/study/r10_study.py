"""Study guide content for Reinforcement Learning for LLMs, episode 10: Partial Credit: Process vs Outcome.

Build:  python framework/study_guide.py rl-llms r10
Every number comes from code/r10_partial_credit (train.py, 2026-11-30/12-01) and episode 9.
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 10",
    "title": "Partial Credit: Process vs Outcome",
    "tagline": "Reward only the answer, or every step on the way?",
    "duration": "2:00",
    "intro": """<p>Episode 9's checker said only right or wrong, so most groups taught nothing. A natural fix is
<b>partial credit</b>: reward each correct step of the working, not only the final answer. This lesson compares such a
<b>process reward</b> with an <b>outcome reward</b> on problems whose steps can be checked. Partial credit gave a much
denser signal and kept the gains it made; it did not teach the step the model could not do, and single runs varied a
lot.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 6 (GRPO, empty groups) and 9 (verifiable
rewards). Code: <code>code/r10_partial_credit</code> (Python with PyTorch and transformers; about 6 hours per run on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Process and outcome rewards",
        "segment": (7.7, 34.9),
        "figures": [{"t": 22.3, "caption": "Outcome reward: only the final answer, 1 or 0. Process reward: partial credit "
                                           "for every correct step."},
                    {"t": 34.7, "caption": "Problems of the form a × b − c + d × e have three checkable steps; the process "
                                           "reward is ½ × final right + ⅙ × each correct step."}],
        "body": [
            """<p>An <b>outcome reward</b> looks only at the final answer. A <b>process reward</b> also looks at the
steps that led to it and gives credit for each correct one. In research on maths reasoning this is called process
supervision; the step judge is often a trained process reward model.</p>""",
            "{fig0}",
            """<p>Our problems (episode 9's) have the form a × b − c + d × e, so each answer has three checkable
intermediate results: step 1 = a × b (two numbers up to 99), step 2 = a × b − c, step 3 = d × e (numbers up to 49).
A program checks whether each appears correctly in the answer. The process reward is ½ for the right final number
plus ⅙ for each correct step, so a fully correct answer still gets 1, and a wrong answer with right steps gets
something.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A process reward credits correct intermediate steps, not only
the final answer.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An answer gets steps 1 and 3 right but step 2 and the final wrong. What is its "
                                    "process reward (2 decimals)?",
             "answer": "0.33.", "why": "0 × ½ + 2 × ⅙ = ⅓.",
             "key": {"parts": [{"label": None, "value": 0.33, "tol": 0.01, "unit": None}]}},
        ],
    },
    {
        "title": "Denser signal, kept gains",
        "segment": (35.4, 63.0),
        "figures": [{"t": 45.7, "caption": "Groups with nothing to learn from: outcome 56% → 69%, process 9% → 39% (first "
                                           "10, steps 21–30, last 10)."},
                    {"t": 62.8, "caption": "Step 3 (the easier product): both rose from 58% to over 80%; outcome fell back "
                                           "to 56%, process kept 81%. Step 1 got worse under both."}],
        "body": [
            """<p>With the outcome reward, 56% of groups in the first 10 steps had all four answers equally rewarded,
rising to 69% at the end: no signal. With partial credit, answers in a group rarely score exactly the same: 9% at the
start, 39% at the end. The process reward simply gives information more often.</p>""",
            "{fig0}",
            """<p>Step by step (64 held-out problems): <b>step 3</b>, the easier multiplication, improved under both
rewards, from 58% to 83% (outcome, step 40) and 88% (process, step 20). The outcome run lost that gain again (56% at
step 60); the process run kept it (81%). <b>Step 1</b>, the harder multiplication, got worse under both (41% → 30%
and 34%).</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Partial credit gives more groups a signal, and it holds on to
the steps the model learns.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The process reward taught the model the harder multiplication.”",
             "answer": "False.", "why": "Step 1 accuracy fell under both rewards.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "The final answer, and credit assignment",
        "segment": (63.5, 91.4),
        "figures": [{"t": 76.2, "caption": "Final answer: outcome 20% → 6%, process → 19%; episode 9's run of the same "
                                           "outcome setup ended at 28%."},
                    {"t": 91.2, "caption": "Under an outcome reward a right step inside a wrong answer is pushed down; "
                                           "partial credit pushes it up."}],
        "body": [
            """<p>The final answer did not improve under either reward. The outcome run fell from 20% to 6%; the process
run ended at 19% (with a peak of 27%). Episode 9's run of the same outcome setup ended at 28%. With 64 problems and
60 steps, single runs vary a lot, so these final numbers should not be over-read; the step-level differences above
are the clearer result.</p>""",
            "{fig0}",
            """<p>One likely reason the outcome run lost its step-3 gain is <b>credit assignment</b>: under an outcome
reward, every token of a wrong answer gets the same negative advantage, including the tokens of steps that were
right. Partial credit separates them, so right steps are pushed up even inside wrong answers.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>An outcome reward blames every step of a wrong answer;
partial credit assigns credit to the steps that earned it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why should we be careful comparing the two final accuracies (6% and 19%)?",
             "answer": "They are single runs on 64 problems; another run of the outcome setup (episode 9) ended at 28%, "
                       "so the difference between runs is larger than the difference between rewards.",
             "why": "Run-to-run variation must be measured before claiming a winner."},
        ],
    },
    {
        "title": "What partial credit can and cannot do",
        "segment": (91.9, 112.1),
        "figures": [{"t": 105.5, "caption": "Process rewards: denser, fairer, keep right steps; they don't teach a step the "
                                            "model can't do, and someone must judge every step."},
                    {"t": 111.9, "caption": "In code: half for the final answer plus a sixth for each intermediate result "
                                            "that appears correctly."}],
        "body": [
            """<p>Process rewards give a <b>denser and fairer</b> signal and <b>keep</b> what the model gets right. They
do not <b>teach</b> a step the model cannot do: RL can only reinforce what the model sometimes produces. And outside
toy problems the steps cannot be checked by a short program; someone has to judge each step, a person or a trained
process reward model, which can itself be fooled like episode 8's reward model.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Partial credit improves the signal, not the model's
abilities; and step judges are another learned reward to watch.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A process reward.",
             "code": """c = check(answer, right_result, steps)     # which steps appear correctly
steps_right = c["step1"] + c["step2"] + c["step3"]
reward = 0.5 * c["final"] + steps_right / 6""",
             "answer": "train.py process trains with it; try weighting step 1 more.",
             "why": "Three lines turn a 0/1 checker into partial credit."},
        ],
    },
]
