"""Study guide content for Reinforcement Learning for LLMs, episode 13: RL for Agents.

Build:  python framework/study_guide.py rl-llms r13
Every number comes from code/r13_rl_for_agents (agent_rl.py, sample_base.py; 2026-12-02).
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 13",
    "title": "RL for Agents",
    "tagline": "Many turns, tool calls, and one reward at the end",
    "duration": "2:06",
    "intro": """<p>An agent acts over several turns: it calls tools, reads their results and is rewarded only at the end.
A tiny model learned by reward alone to use a calculator for three-number addition. With 300 demonstrations in its
pre-training it went from 14% to 100%, always making exactly two calls; with 60, it never found the tool, because no
sampled tool episode was ever right. RL on whole episodes shares one reward across all turns and must not train on the
tool's output.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1-6 (the tiny model, REINFORCE, GRPO); the Agents
series on tool calls. Code: <code>code/r13_rl_for_agents</code> (Python with PyTorch; about 10 minutes per run on a
CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Episodes with tools",
        "segment": (7.7, 45.5),
        "figures": [{"t": 17.9, "caption": "One answer and one reward, against an agent: several turns of tool calls and "
                                           "results, one reward at the very end."},
                    {"t": 37.0, "caption": "The model writes “47+38?”, the environment appends “85;”, and so on; reward 1 "
                                           "only if the final answer is right; observations are left out of the loss."},
                    {"t": 45.3, "caption": "Pre-training: 3,000 direct answers plus a few tool demonstrations; answering "
                                           "directly, 13% right."}],
        "body": [
            """<p>In episodes 1-12 the model wrote one answer and got one reward. An <b>agent</b> acts over several
turns: it calls a tool, reads the result, maybe calls again, and only at the very end of the <b>episode</b> receives a
reward.</p>""",
            "{fig0}",
            """<p>Our environment: three two-digit numbers, "47+38+12=". The model writes one character at a time. If it
writes a call such as "47+38?", the environment computes it and appends "85;". The episode ends when the model writes
an answer and ".". Reward 1 if the final answer is 97, else 0. The appended characters are <b>observations</b>: the
model did not choose them, so they are excluded from the loss.</p>""",
            "{fig1}",
            """<p>The base model (tiny_gpt, 2 layers × 64) is pre-trained on 3,000 direct answers and a few complete
tool-use demonstrations. Answering directly, it gets about 13% of new questions right.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>An agent episode mixes the model's actions and the
environment's observations; only the actions are trained.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why must the tool's output be excluded from the loss?",
             "answer": "The model did not write it; raising or lowering its probability would train the model to predict "
                       "the tool (or to imitate its output) instead of improving its own decisions.",
             "why": "Only actions should get credit or blame."},
        ],
    },
    {
        "title": "RL can only reinforce what it samples",
        "segment": (46.0, 61.1),
        "figures": [{"t": 60.9, "caption": "60 demonstrations: 33 of 2,048 sampled episodes call the tool, none of them "
                                           "right; tool calls fall towards zero; accuracy 13% → 12%."}],
        "body": [
            """<p>With 60 demonstrations the base model called the tool in 33 of 2,048 sampled episodes (1.6%), and
none of those episodes ended with the right answer. With no rewarded tool episode, GRPO had nothing to reinforce: tool
calls drifted towards zero, and after 600 steps the model never called the tool (accuracy 13% → 12%).</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>With a reward only at the end, exploration decides whether RL
can find a behaviour at all.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A behaviour is sampled in 1.6% of episodes and succeeds in 0% of those. How many "
                                    "rewarded examples of it will 600 steps × 256 episodes produce?",
             "answer": "0.", "why": "No sampled episode with the behaviour is rewarded, so the expected number is 0.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Learning to use the tool",
        "segment": (61.6, 98.6),
        "figures": [{"t": 79.3, "caption": "300 demonstrations: accuracy 14% → 89% after 50 steps → 100% from step 300, "
                                           "always two calls; with the tool disabled, ~13%."},
                    {"t": 98.4, "caption": "Step 50: a copying error in the first call (17 → 27) makes the whole episode "
                                           "worth 0; consistently punished, it is gone by step 300."}],
        "body": [
            """<p>With 300 demonstrations, 9% of sampled episodes called the tool at the start of training and 78% of
those were right. GRPO on whole episodes (32 questions × 8 episodes per step, advantage = reward − group mean) took it
from there: after 50 steps 89% of new questions were right, and from step 300 every episode makes exactly two calls
and every answer is right. The same training with the tool disabled stays near 13%.</p>""",
            "{fig0}",
            """<p><b>Credit across turns.</b> At step 50 a typical failure copies 17 as 27 in the first call; every later
turn is correct, but the reward is 0, so every character the model wrote in that episode is pushed down, including the
good turns. Across many episodes, the good turns are rewarded in successful episodes and only the copying error is
punished consistently; by step 300 it is gone.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>One end-of-episode reward, shared by every turn, still teaches
the right turns when averaged over many episodes.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“In a failed episode, GRPO pushes down only the character that caused the failure.”",
             "answer": "False.", "why": "Every character the model wrote in the episode gets the same negative advantage; "
                                        "the error is singled out only by averaging over many episodes.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Agent RL in one line",
        "segment": (99.1, 119.9),
        "figures": [{"t": 112.7, "caption": "Agent RL = RL on whole episodes: one reward, credit shared across turns, tool "
                                            "outputs masked; exploration decides."},
                    {"t": 119.7, "caption": "Sum the log-probabilities of the characters the model wrote; weight by the "
                                            "episode's advantage."}],
        "body": [
            """<p>Agent RL is RL on whole episodes: one reward at the end, credit shared across turns, tool outputs
masked out of the loss. And exploration decides everything: the model must already try the tool sometimes, and
succeed with it sometimes, before RL can make it a habit. Caveats: one seed, a tiny model and a very simple tool.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Mask the observations, reward the episode, and make sure the
behaviour you want is sometimes sampled.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The episode loss.",
             "code": """lp = log_softmax(model(idx), -1).gather(-1, next_chars)
logp = (lp * written_by_model).sum(-1)
loss = -(advantage * logp).mean()""",
             "answer": "agent_rl.py builds written_by_model during the rollout; try 120 demonstrations.",
             "why": "The mask is the whole difference from single-answer RL."},
        ],
    },
]
