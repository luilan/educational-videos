"""Study guide content for Reinforcement Learning for LLMs, episode 11: Learning to Think Longer.

Build:  python framework/study_guide.py rl-llms r11
Every number comes from code/r11_learning_to_think_longer (train.py plain / penalty, 2026-12-01/02) and episode 7.
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 11",
    "title": "Learning to Think Longer",
    "tagline": "Reward the right answer, and watch the answers grow",
    "duration": "2:04",
    "intro": """<p>Told to answer in one short sentence, Qwen2.5-0.5B solves 16% of our word problems; explaining step
by step it solves 91%. With a reward for correct answers only, and nothing about length, GRPO rediscovers this: answers
double in length and accuracy reaches 80%, and the gain needs the extra tokens. A small price per token delays the
discovery for 30 steps, then produces compact working: 69% at 27 tokens.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 6 (GRPO), 7 (the word problems) and 9
(verifiable rewards). Code: <code>code/r11_learning_to_think_longer</code> (Python with PyTorch and transformers; about
5.5 and 3.5 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Correctness only",
        "segment": (7.7, 51.9),
        "figures": [{"t": 21.4, "caption": "Episode 7's data: told to be brief 16% right (18 words); step by step 91% "
                                           "(113 words)."},
                    {"t": 33.3, "caption": "GRPO with a checker: reward 1 if right, 0 otherwise, nothing about length; "
                                           "60 steps."},
                    {"t": 51.7, "caption": "Accuracy 16% → 80%, answers 22 → 45 tokens; “Omar now has 35 apples.” becomes "
                                           "worked arithmetic."}],
        "body": [
            """<p>Every question ends with “Answer in one short sentence.” In episode 7's data, short answers were right
16.5% of the time (18 words on average) and step-by-step answers 90.8% (113 words). Can RL discover that working
pays, when the reward only checks the answer?</p>""",
            "{fig0}",
            "{fig1}",
            """<p>GRPO (8 questions × 4 answers per step, top 4 layers, 60 steps) with a checker reward: accuracy on 64
held-out problems climbs from 16% to 52% in 10 steps and 80% by step 60, while answers grow from 22 to 45 tokens. The
model shows its working despite the instruction: “Omar now has 35 apples.” becomes “Omar initially had 25 apples and
bought 4 * 7 = 28 more apples. So he currently owns 25 + 28 = 53 apples.”</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Reward correctness alone and the model buys accuracy with
tokens.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does the reward not need to mention length for answers to grow?",
             "answer": "Longer answers that work through the steps are right more often; GRPO raises the probability of "
                       "answers that beat their group, so the longer style spreads.",
             "why": "Length is selected because it correlates with reward."},
        ],
    },
    {
        "title": "Test-time compute, learned",
        "segment": (52.4, 67.7),
        "figures": [{"t": 67.5, "caption": "Accuracy with the output capped: the trained model gets 22% at 32 tokens and 80% "
                                           "at 64; the start model 16% at any cap."}],
        "body": [
            """<p>Is the gain really in the extra tokens? Cap the output. The start model gets at most 16% at any cap.
The trained model gets 2% at 16 tokens, 22% at 32 and 80% from 64: its accuracy lives in the tokens it spends working.
This is <b>test-time compute</b>: more computation at answer time, here learned from the reward rather than requested by
a prompt.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>RL can teach a model to spend tokens where they buy
accuracy.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many percentage points does the trained model gain when its cap goes from 32 to "
                                    "64 tokens (21.9% → 79.7%)?",
             "answer": "57.8.", "why": "79.7 − 21.9 = 57.8.",
             "key": {"parts": [{"label": None, "value": 57.8, "tol": 0.1, "unit": None}]}},
        ],
    },
    {
        "title": "A price per token",
        "segment": (68.2, 111.9),
        "figures": [{"t": 81.0, "caption": "With a length penalty (0.002 per token) the model stays short and mostly wrong "
                                           "for 30 steps."},
                    {"t": 96.4, "caption": "Then compact working: 69% at 27 tokens; capped at 32 tokens it beats the plain "
                                           "model, 39% vs 22%."},
                    {"t": 111.7, "caption": "Correctness-only rewards buy accuracy with tokens (DeepSeek-R1's answers grew "
                                            "too); a length penalty slows the discovery but teaches a shorter way."}],
        "body": [
            """<p>The second run subtracts 0.002 per generated token: 25 extra tokens cost 0.05, far less than a right
answer is worth. Yet for 30 steps the model stays short and mostly wrong (16-25%): longer answers are punished
immediately, while their benefit arrives only when a whole answer is right.</p>""",
            "{fig0}",
            """<p>Then it finds compact working, “After purchasing the bags, Omar has 25 + (4*7) = 25+28=53 apples.”,
and reaches 69% at 27 tokens (the plain run: 80% at 45). Capped at 32 tokens it beats the plain model, 39% to 22%.</p>""",
            "{fig1}",
            """<p>Reasoning models such as DeepSeek-R1 showed the same: under RL with correctness rewards, their answers
grew. Length penalties are the usual way to keep that growth in check, at the cost of slower learning.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A length penalty trades accuracy for brevity and can delay the
discovery of useful reasoning.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The two rewards.",
             "code": """right = check(answer, problem)
reward = float(right) - 0.002 * n_tokens""",
             "answer": "train.py takes 'plain' or 'penalty'; try a penalty of 0.0005.",
             "why": "One coefficient decides how much thinking is worth."},
        ],
    },
]
