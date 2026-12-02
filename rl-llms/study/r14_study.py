"""Study guide content for Reinforcement Learning for LLMs, episode 14: Self-Play (series finale).

Build:  python framework/study_guide.py rl-llms r14
Every number comes from code/r14_self_play (selfplay.py, run_<rule>_n3_150.json; 2026-12-02).
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 14",
    "title": "Self-Play",
    "tagline": "A model that writes its own problems",
    "duration": "2:09",
    "intro": """<p>In self-play a model makes its own training data: a proposer writes problems, a solver learns from
them. A tiny proposer picked the difficulty of addition problems for a tiny solver. Rewarded for the solver's failures,
the proposer ran away to impossible problems and the solver got worse. Rewarded as in Absolute Zero (only problems the
solver sometimes solves count), it stayed at the frontier and the solver mastered it, but it never climbed further:
the next rung was too far.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1-6 (the tiny model, REINFORCE, GRPO) and 12
(pass@k). Code: <code>code/r14_self_play</code> (Python with PyTorch; about 8 minutes per rule on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Proposer and solver",
        "segment": (7.7, 42.4),
        "figures": [{"t": 21.8, "caption": "AlphaZero played itself; Absolute Zero (May 2025) proposes and solves its own "
                                           "coding tasks with no human data."},
                    {"t": 42.2, "caption": "The solver's accuracy by digits (a down, b across): 64% at 2+2 digits, almost "
                                           "nothing at 3 or 4. Each round the proposer picks 64 problems."}],
        "body": [
            """<p><b>Self-play</b> lets a system make its own training data. AlphaZero improved at Go by playing against
itself. <b>Absolute Zero</b> (Zhao et al., arXiv 2505.03335, May 2025) applies the idea to an LLM: the same model
proposes coding tasks, solves them, and a code executor checks both, with no human-written training data.</p>""",
            "{fig0}",
            """<p>Our version: addition with 1 to 4 digits per number, 16 difficulty levels. The solver (tiny_gpt) was
pre-trained on sums with up to 2 digits plus 150 with a 3-digit number: it gets 64% at 2+2 digits, 0-2% with a 3-digit
number and 0% with 4 digits. The proposer is a softmax over the 16 levels. Each round it picks 64 problems, the solver
answers each 8 times and is trained with GRPO on the checker's reward, and the proposer is trained with REINFORCE on
its own reward.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>In self-play the proposer's reward decides what the solver
gets to learn.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does the solver need 8 tries per problem, not 1?",
             "answer": "GRPO compares answers to the same problem; with one try there is no group to compare, and the "
                       "proposer's reward needs the solver's success rate, which 8 tries estimate.",
             "why": "Both learners use the group of 8."},
        ],
    },
    {
        "title": "The adversarial proposer runs away",
        "segment": (42.9, 60.0),
        "figures": [{"t": 59.8, "caption": "Reward = the solver's failures: 99% of problems become 4-digit + 1-digit sums "
                                           "the solver never solves; 2+2 digits falls 64% → 14%."}],
        "body": [
            """<p>Rewarded with 1 − (the solver's success rate), the proposer moves to the problems the solver never
solves: by the end, 99% of its problems add a 4-digit and a 1-digit number. Every group of answers then fails, so GRPO
gives the solver no signal at all (64 of 64 groups after round 1,000), and what it knew decays: 2+2 digits falls from
64% to 14%, and even 1+1 digits from 100% to 86%. One likely reason for the decay is the optimizer's momentum, which
keeps moving the weights after the gradients stop.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>An opponent rewarded only for your failures pushes you where
you cannot learn.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If every answer in a group gets reward 0, GRPO pushes all of them down.”",
             "answer": "False.", "why": "The advantage is reward − group mean = 0 for all of them, so the group gives no "
                                        "gradient at all.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Reward only what is sometimes solved",
        "segment": (60.5, 79.6),
        "figures": [{"t": 79.4, "caption": "Absolute Zero's rule: the proposer stays at 2-digit sums; 2+2 digits 64% → 98% "
                                           "(random problems 74%, learnability 98%)."}],
        "body": [
            """<p>Absolute Zero's proposer reward is 1 − r̄ if the solver solves the task at least once in 8 tries
(r̄ > 0), and 0 otherwise: impossible tasks earn nothing, and so do trivial ones (r̄ = 1). With this rule the proposer
concentrates on the frontier, 2-digit sums (86% of its problems), and the solver goes from 64% to 98% at 2+2 digits.
Random problems from all 16 levels reach 74%; a learnability reward r̄(1 − r̄) also reaches 98%.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Rewarding problems that are hard but sometimes solved builds a
curriculum at the edge of the solver's ability.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A problem is solved in 3 of 8 tries. What proposer reward does Absolute Zero's rule "
                                    "give (3 decimals)?",
             "answer": "0.625.", "why": "1 − 3/8 = 0.625.",
             "key": {"parts": [{"label": None, "value": 0.625, "tol": 0.001, "unit": None}]}},
        ],
    },
    {
        "title": "Rungs close enough",
        "segment": (80.1, 103.4),
        "figures": [{"t": 90.5, "caption": "2+2 digits climbs to ~98%; the 3-digit levels stay near 2%: once 97% of "
                                           "proposed problems are solved, neither side gets signal."},
                    {"t": 103.2, "caption": "Self-play needs a reward that ignores impossible problems and a ladder whose "
                                            "rungs are close enough."}],
        "body": [
            """<p>The curriculum stops at the frontier. After round 1,000, 97% of the proposed problems are solved, so
the solver's groups and the proposer's rewards carry almost no signal, while the next rung (a 3-digit number, solved
about 2% of the time) is too far away to be picked up. Without the 150 three-digit examples the picture is the same.
The tiny model's fixed position embeddings make longer numbers especially hard (a length-generalization problem).</p>""",
            "{fig0}",
            """<p>So self-play needs two things: a reward that ignores impossible problems, and a ladder whose rungs are
close enough to climb. AlphaZero had one built in: its opponent was always exactly as strong as itself.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Self-play climbs only as far as the next step is
occasionally reachable.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Suggest a change to the levels that might let the curriculum climb to 3 digits.",
             "answer": "Finer rungs: e.g. 3-digit numbers just above 100 (100-150), or mixing a few 3-digit examples "
                       "into every round, so the next level is solved sometimes rather than ~2% of the time.",
             "why": "The proposer can only reward what the solver occasionally solves."},
        ],
    },
    {
        "title": "The series in one page",
        "segment": (103.9, 125.1),
        "figures": [{"t": 118.5, "caption": "Part 1: learning from a score. Part 2: what to reward. Part 3: reasoning and "
                                            "beyond."},
                    {"t": 124.9, "caption": "Absolute Zero's proposer reward in four lines."}],
        "body": [
            """<p><b>Part 1, learning from a score:</b> REINFORCE turns a grade into a gradient; baselines and group
comparisons (GRPO) reduce noise; a KL leash keeps the model close to where it started; PPO takes small, safe steps.
<b>Part 2, what to reward:</b> reward models learned from preferences can be hacked; code checkers are honest but
sparse; partial credit per step gives denser signal. <b>Part 3, reasoning and beyond:</b> answers grow longer when
length helps; RL can sharpen what a model already does or, on a weak model, teach new solutions; agents learn from one
reward per episode of tool calls; and self-play can build its own curriculum, as far as the rungs allow.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>RL can only reinforce what the model sometimes does right:
signal is everything.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The proposer's reward.",
             "code": """def proposer_reward(solve_rate):
    if solve_rate == 0:
        return 0.0
    return 1 - solve_rate""",
             "answer": "selfplay.py runs all four rules; try finer levels.",
             "why": "The zero case is what stops the runaway."},
        ],
    },
]
