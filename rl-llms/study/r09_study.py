"""Study guide content for Reinforcement Learning for LLMs, episode 9: Verifiable Rewards.

Build:  python framework/study_guide.py rl-llms r09
Every number comes from code/r09_verifiable_rewards (train.py, base_test.py, 2026-11-29).
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 9",
    "title": "Verifiable Rewards",
    "tagline": "Grade with code: it can't be fooled, but it says little",
    "duration": "2:02",
    "intro": """<p>Episode 8 showed a learned reward being hacked. For maths and code there is an alternative: grade
with a program, which says only whether the answer is right. This is a <b>verifiable reward</b>, the kind used to
train reasoning models. We ran the same RL twice on harder problems, once with episode 7's reward model and once with
a checker. The reward model collapsed accuracy to 2%; the checker could not be fooled, but it moved slowly, and the
lesson explains why.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 6 (GRPO and empty groups), 7 and 8 (reward
models and reward hacking). Code: <code>code/r09_verifiable_rewards</code> (Python with PyTorch and transformers;
about 7 hours per run on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A program as the grader",
        "segment": (7.7, 34.5),
        "figures": [{"t": 21.6, "caption": "Two graders: a reward model learned from preferences (can be fooled) and a "
                                           "checker program (right or not)."},
                    {"t": 34.3, "caption": "Harder problems with two 2-digit multiplications: the model starts at 20% on "
                                           "64 held-out problems; two runs, identical except for the reward."}],
        "body": [
            """<p>A <b>verifiable reward</b> comes from a program that checks the answer: for arithmetic, compare the
last number with the right result; for code, run the tests. It cannot be flattered or confused by format, because it
only looks at whether the answer is right.</p>""",
            "{fig0}",
            """<p>To give RL room to improve we made the problems harder: three steps with two multiplications of
two-digit numbers (“Raj buys 54 packs of 26 stickers, gives away 134 stickers, then buys 24 more packs of 20…”).
Qwen2.5-0.5B-Instruct got 20% of 64 held-out problems right. We ran GRPO twice, 60 steps each, identical except for
the reward: the checker, or episode 7's reward model.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A verifiable reward is computed by a program that checks the
answer, not by a model that judges it.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Give one task where a verifiable reward is easy and one where it is impossible.",
             "answer": "Easy: arithmetic, or code with tests. Impossible: “write a friendly email” or “explain gravity "
                       "to a child”, where no program can decide what is right.",
             "why": "Verifiable rewards need a checkable answer."},
        ],
    },
    {
        "title": "The two runs",
        "segment": (35.0, 60.2),
        "figures": [{"t": 48.5, "caption": "Reward model as the reward: score −0.55 → +2.78, accuracy 20% → 2%."},
                    {"t": 60.0, "caption": "Checker as the reward: accuracy 20% → 28%, never below its start (64 "
                                           "problems: one problem is 1.6 points)."}],
        "body": [
            """<p>With the <b>reward model</b>, episode 8's story again, faster: its score climbed from −0.55 to +2.78,
and held-out accuracy fell from 20% to <b>2%</b> by step 40. On the training answers it went from 16.6% to 0.6%.
This reward model was trained on easier problems; on these it is out of its depth, and the policy found that out.</p>""",
            "{fig0}",
            """<p>With the <b>checker</b>, accuracy went from 20% to <b>28%</b> (peaks of 30%), and never fell below its
start. That is modest, and with 64 problems partly noise: one problem is 1.6 points, and on the training answers
accuracy did not clearly rise (25% → 20%). But nothing could be faked.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Same model, same budget: the learned reward drove accuracy to
2%; the verifiable reward kept it honest but moved it little.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "On 64 problems, how many problems is the checker run's gain from 20.3% to 28.1%?",
             "answer": "5.", "why": "13 → 18 problems right; 5 × 1.56 ≈ 7.8 points.",
             "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Why the checker is slow",
        "segment": (60.7, 91.0),
        "figures": [{"t": 77.1, "caption": "A checker says 0 or 1; groups whose answers all get the same reward teach "
                                           "nothing: 61% of the checker's groups, 0% of the reward model's."},
                    {"t": 90.8, "caption": "Both runs still compute 54 × 26 wrongly (1384, 1364; right 1404)."}],
        "body": [
            """<p>The checker gives only 0 or 1. With GRPO's group baseline (episode 6), a group whose four answers are
all wrong, or all right, has zero advantage everywhere and teaches nothing. That happened in <b>61%</b> of the
checker's groups. The reward model's scores always differ a little, so <b>0%</b> of its groups were empty: it always
gives a signal, often the wrong one. Sparse and honest against dense and misleading.</p>""",
            "{fig0}",
            """<p>There is also a ceiling. At the end of training both models still made the first multiplication wrong:
54 × 26 = 1384 (reward-model run) and 1364 (checker run), against 1404. RL mostly makes the right answers a model
can already find come out more often; whether it can teach a genuinely new skill is the question of episode 12.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>A 0/1 checker is a sparse signal: on hard problems most
groups carry no information.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With groups of 4 and a success rate of 20% per answer (independent), what is the "
                                    "chance that all four answers in a group are wrong (2 decimals)?",
             "answer": "0.41.", "why": "0.8⁴ = 0.4096.",
             "key": {"parts": [{"label": None, "value": 0.41, "tol": 0.01, "unit": None}]}},
            {"kind": "tf", "q": "“Larger groups make empty groups less likely.”",
             "answer": "True.", "why": "With more answers per question, it is more likely that at least one differs "
                                       "(episode 6: 92% empty with 2 answers, 70% with 16).",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Honest but sparse",
        "segment": (91.5, 113.0),
        "figures": [{"t": 106.7, "caption": "Checker: honest but sparse. Reward model: dense but foolable. Reasoning models "
                                            "are trained with checkers, on problems at the right difficulty, with many "
                                            "answers per question."},
                    {"t": 112.8, "caption": "In code: the reward is one comparison of the last number with the right "
                                            "result."}],
        "body": [
            """<p>A verifiable reward is <b>honest but sparse</b>; a reward model is <b>dense but foolable</b>. This is
why reasoning models are trained with checkers where a checker exists (maths, code), and why the recipes care so
much about which problems to train on: hard enough that the model sometimes fails, easy enough that it sometimes
succeeds, with many answers per question so that groups are mixed. Our small model, few answers per group and hard
problems were the wrong side of all three.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Use a checker when you can, and choose problems and group
sizes so that its 0/1 signal is not mostly silence.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A verifiable reward.",
             "code": """def reward(answer, right):
    return float(last_number(answer) == right)    # verifiable""",
             "answer": "train.py checker trains with it; try groups of 8, or easier problems.",
             "why": "The whole grader is one comparison."},
        ],
    },
]
