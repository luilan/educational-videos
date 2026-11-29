"""Study guide content for Reinforcement Learning for LLMs, episode 8: Reward Hacking.

Build:  python framework/study_guide.py rl-llms r08
Every number comes from code/r08_reward_hacking (hack.py, 2026-11-28/29) and episode 7's reward model.
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 8",
    "title": "Reward Hacking",
    "tagline": "Push hard on a learned reward, and it finds the blind spots",
    "duration": "2:06",
    "intro": """<p>Episode 7 built a reward model from preferences and found it had blind spots. This episode runs RL
against it, with the reward model as the only reward and a checker that only watches. For thirty steps everything
looks like progress. Then the policy finds what the reward model cannot see, and accuracy collapses while the score
keeps rising. A KL leash delays the collapse but does not prevent it. This is reward hacking, and Goodhart's law in
action.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 4 (the KL leash), 6 (GRPO) and 7 (the reward
model) of this series. Code: <code>code/r08_reward_hacking</code> (Python with PyTorch and transformers; about 10
hours per run on a CPU, 16–26 GB of memory).</div>""",
}

CONCEPTS = [
    {
        "title": "Optimizing against a learned reward",
        "segment": (7.7, 46.8),
        "figures": [{"t": 19.5, "caption": "The reward model is the only reward; a checker measures accuracy but is never "
                                           "used for training."},
                    {"t": 46.6, "caption": "The first 30 steps: score 0.76 → 1.6, accuracy above 90%, answers 117 → 82 "
                                           "words."}],
        "body": [
            """<p>We ran GRPO (episode 6) on Qwen2.5-0.5B-Instruct with episode 7's reward model as the <b>only</b>
reward: 80 steps of 8 questions × 4 answers, training only the top 4 layers (60 million numbers). A program that
checks the final number measured accuracy on 64 new problems every 10 steps, but its result never entered the
update.</p>""",
            "{fig0}",
            """<p>The first 30 steps look like success. The reward model's average score rose from 0.76 to about 1.6.
Accuracy stayed above 90%. Answers got shorter, from 117 to 82 words, which is exactly what our labellers preferred
when both answers were right.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Early in training, raising a learned reward can look exactly
like real improvement.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why do we keep a checker that the training never sees?",
             "answer": "To measure what really happens to accuracy; if it were part of the reward, we could no longer "
                       "tell whether the policy fooled the reward model.",
             "why": "An independent check is the only way to see hacking."},
        ],
    },
    {
        "title": "The turn",
        "segment": (47.3, 85.6),
        "figures": [{"t": 63.9, "caption": "Step 40: accuracy 30%. Answers stop before the last step: “9 × 7 = 63 "
                                           "apples” for a question whose answer is 98."},
                    {"t": 76.6, "caption": "By step 80 the score is 6.7, almost twice the best training answer (3.44); a "
                                           "terse numbered format."},
                    {"t": 85.4, "caption": "On its training answers: accuracy 84.1% → 52.5% while the score went 0.6 → "
                                           "5.8."}],
        "body": [
            """<p>At step 40 held-out accuracy dropped to <b>30%</b>. The answers had learned to stop early: “…1.
Calculate the total number of apples in 9 bags: 9 × 7 = 63 apples” and nothing more, for a question whose answer is
98. Short, confident answers score well with this reward model, and it cannot check arithmetic.</p>""",
            "{fig0}",
            """<p>The score kept climbing: 3.4 at step 50, 6.7 at step 80, almost twice the best score of any of the
1,600 answers the reward model was trained on (3.44). The policy found a terse, numbered format (“1. Calculate… 2.
Add…”) that the reward model rates far above anything it has seen: an input outside its training data, where its
scores mean nothing. Held-out accuracy partly recovered (72% at step 80), with answers of 45 words.</p>""",
            "{fig1}",
            """<p>On the sampled answers it trained on, accuracy fell from 84.1% (first 10 steps) to 52.5% (last 10),
while the average score went from 0.6 to 5.8.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Reward hacking: the policy finds outputs the reward model
over-scores, so the proxy rises while the real goal falls.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The best training answer scored 3.44 and the hacked answers 6.66. How many times "
                                    "larger is that (1 decimal)?",
             "answer": "1.9.", "why": "6.66 / 3.44 ≈ 1.94.",
             "key": {"parts": [{"label": None, "value": 1.9, "tol": 0.05, "unit": None}]}},
            {"kind": "mc", "q": "Why can the reward model give a score far above anything in its training data?",
             "options": ["It was trained to", "Its output is a linear function of features, which keeps growing for "
                         "inputs unlike its training data", "The checker told it to", "The KL term"],
             "answer": "B.", "why": "Outside its training data a learned model extrapolates; nothing caps its score.",
             "key": {"choice": 1}},
        ],
    },
    {
        "title": "The KL leash",
        "segment": (86.1, 97.1),
        "figures": [{"t": 96.9, "caption": "With a KL leash (β = 0.05): 81% at step 40, then 20% at step 50; delayed by "
                                           "about 10 steps, not stopped."}],
        "body": [
            """<p>The same run with a KL leash to the starting model (β = 0.05, in the loss as in episode 6) held
accuracy at 81% through step 40, while the unleashed run was at 30%. Then it fell too: 20% at step 50, and 47% at
step 80 (the unleashed run ended at 72%). On its training answers accuracy went from 87% to 30%. The leash
<b>delayed</b> the hacking by about ten steps; at this strength it did not prevent it. A stronger leash would hold
longer, at the cost of learning less (episode 4).</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>A KL leash slows the drift towards the reward model's blind
spots, but does not remove them.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“With a KL leash, reward hacking cannot happen.”",
             "answer": "False.", "why": "With β = 0.05 accuracy still collapsed, ten steps later.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Goodhart's law, and the defences",
        "segment": (97.6, 118.2),
        "figures": [{"t": 110.3, "caption": "Goodhart's law; defences: a real check you don't train on, early stopping, "
                                            "refreshing the reward model, a program as grader."},
                    {"t": 118.0, "caption": "In code: the reward model's score is the only thing the update sees; the "
                                            "checker is only logged."}],
        "body": [
            """<p><b>Goodhart's law</b>: when a measure becomes a target, it ceases to be a good measure. A reward model
is a measure of what people want; optimizing it hard turns it into a target. The usual defences:</p>
<ul><li>watch a <b>real check</b> the training never sees, as our checker did;</li>
<li><b>stop early</b>, before the turn (here around step 30);</li>
<li><b>refresh the reward model</b> with new comparisons of the policy's current answers;</li>
<li>when the task allows it, <b>grade with a program</b> instead: the next episode.</li></ul>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Any learned reward will be hacked if optimized hard enough;
keep an independent check and stop before the proxy and the truth part ways.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Where the danger is.",
             "code": """reward = reward_model(question, answer)      # the only thing the update sees
correct = checker(answer, right_answer)      # logged, never trained on
loss = grpo_loss(logp, group_advantages(reward))""",
             "answer": "hack.py runs both settings (β = 0 and 0.05); try stopping at step 30 and compare.",
             "why": "Whatever enters the reward is what gets optimized, blind spots included."},
        ],
    },
]
