"""Study guide content for The Frontier: Self-Improvement and Memory, episode 14: Memory in the Weights.

Build:  python framework/study_guide.py frontier x14
Every number comes from code/x14_memory_in_the_weights (weights.py, sweep.py; 2026-12-02).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 14",
    "title": "Memory in the Weights",
    "tagline": "Keep training the model, and watch what it forgets",
    "duration": "2:21",
    "intro": """<p>Instead of a memory beside the model, keep fine-tuning the model itself. We taught Qwen2.5-0.5B nine
new facts and then three changes, and measured how much of what it already knew survived. The learning rate decided
most of it: full fine-tuning kept 85%, 62% or 0% of old knowledge while learning the same facts. At each method's best
rate, sparse updates to a few neurons kept 98%, low-rank adapters 91%, full fine-tuning 76%. But the targeted updates
stored facts more narrowly, and every method forgot the facts it had learned an hour earlier.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 10 of this series (the unit rules); Foundations
on gradient descent; LLMs in Practice on fine-tuning and LoRA. Code: <code>code/x14_memory_in_the_weights</code>
(Python with PyTorch and transformers; a few minutes per run, ~25 minutes for the sweep on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Facts in the weights",
        "segment": (7.7, 35.0),
        "figures": [{"t": 18.5, "caption": "Keep training the model on new facts: memory in the weights, at the risk of "
                                           "catastrophic forgetting."},
                    {"t": 34.8, "caption": "New facts asked with no context (phase 1: 9 rules, phase 2: the 3 that "
                                           "change); old knowledge: 89 questions the model already answered right."}],
        "body": [
            """<p>Episodes 10-13 kept memory outside the model. The other option is to keep training the model after
deployment, so that new facts live in its weights. The known danger is <b>catastrophic forgetting</b>: gradient steps
for the new facts also change what the model already knew.</p>""",
            "{fig0}",
            """<p>The new facts are episode 10's unit rules, asked with no context ("How many glorbs is 1 glorp?" → 5).
Phase 1 teaches all nine; phase 2 teaches only the three whose number changed, as a stream would. Old knowledge is
measured on the 89 of 95 questions (capitals and times-table products) that the original model answered right. Every
run trains until it answers every taught question right, so methods are compared at the same level of learning.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Writing memory into weights is training, and training
changes more than the new facts.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why train every method until it answers every taught fact right, instead of for a "
                                   "fixed number of steps?",
             "answer": "So methods are compared at the same level of learning: a method that barely learned would also "
                       "barely forget, which says nothing about the trade-off.",
             "why": "Forgetting must be compared at equal learning."},
        ],
    },
    {
        "title": "The learning rate decides",
        "segment": (35.5, 63.2),
        "figures": [{"t": 50.9, "caption": "Full fine-tuning learns the 9 facts at every rate but keeps 0%, 62% or 85% "
                                           "of old knowledge (learning rates 3×10⁻⁵, 10⁻⁵, 3×10⁻⁶)."},
                    {"t": 63.0, "caption": "Each method at its best rate, after phase 1 / phase 2: full 85/76%, LoRA "
                                           "91/91%, sparse 98/98%."}],
        "body": [
            """<p>Full fine-tuning (all weights, Adam) learned the same nine facts at three learning rates, in 5 to 15
steps. At 3×10⁻⁵ it kept none of its old knowledge, at 10⁻⁵ 62%, at 3×10⁻⁶ 85%. How much is destroyed depends far
more on the size of the update than on the facts.</p>""",
            "{fig0}",
            """<p>Each method was run at three learning rates, and the rate that kept most old knowledge is reported (the
same rule for every method, chosen on the same measurements; disclosed). After both phases: full fine-tuning 76%,
low-rank adapters (LoRA, rank 8 on every projection) 91%, sparse updates 98%.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Forgetting is a property of the update: its size and how many
weights it touches.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Old knowledge was 89 questions. How many did full fine-tuning at 10⁻⁵ still "
                                    "answer right after phase 2 (28.1%)?",
             "answer": "25.", "why": "0.281 × 89 ≈ 25.",
             "key": {"parts": [{"label": None, "value": 25, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "Sparse updates",
        "segment": (63.7, 86.7),
        "figures": [{"t": 86.5, "caption": "The 1,000 of 116,736 MLP neurons that fire much more on the new facts than on "
                                           "ordinary text, per layer; only they change. Sparse memory finetuning (Meta, "
                                           "Oct 2025): −89% full, −71% LoRA, −11% sparse."}],
        "body": [
            """<p>Sparse updates score every MLP neuron by its average activation on the new facts divided by its
activation on ordinary background sentences, keep the top 1,000 of 116,736 (0.9%), and train only their input and
output weights; every other gradient is masked to zero. This stands in for <b>sparse memory finetuning</b> (Lin et
al., FAIR at Meta and UC Berkeley, arXiv 2510.15103, October 2025), which adds a dedicated memory layer and updates only
the slots a batch uses much more than background data (TF-IDF). On a stream of facts they report held-out
NaturalQuestions dropping 89% with full fine-tuning, 71% with LoRA and 11% with sparse memory finetuning.</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>Update only the parameters the new facts use and ordinary
inputs don't, and little else changes.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why divide by the activation on background text instead of choosing the neurons "
                                   "that are most active on the new facts?",
             "answer": "Neurons that are very active on everything (general-purpose features) would be chosen too, and "
                       "changing them damages old knowledge; the ratio picks neurons specific to the new facts.",
             "why": "The same reason TF-IDF divides by document frequency."},
        ],
    },
    {
        "title": "Narrow storage, and the newest go first",
        "segment": (87.2, 116.0),
        "figures": [{"t": 100.8, "caption": "Asked another way: full fine-tuning 100%, LoRA and sparse 56%; using a fact "
                                            "(3 glorps in glorbs): 0-11% for all."},
                    {"t": 115.8, "caption": "Phase 2 trained only the 3 changed rules: of the 6 unchanged phase-1 rules, "
                                            "full and LoRA kept none, sparse kept 2."}],
        "body": [
            """<p>Changing less stores the fact more narrowly. Asked another way ("1 glorp is how many glorbs?"), full
fine-tuning answered all nine facts; LoRA and sparse updates at their best rates 56%. Using a fact inside a question
("How many glorbs is 3 glorps?") failed for every method (0-11%).</p>""",
            "{fig0}",
            """<p>In phase 2 only the three changed rules were trained, and all three were learned. But of the six rules
from phase 1 that did not change, full fine-tuning and LoRA kept none and sparse updates kept two. The newest memories
were the first to go; mixing old facts back into training (replay) is the usual remedy, not tested here.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Targeted updates protect old knowledge but generalize less,
and none of the methods protects recently learned facts.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“Sparse updates protect every fact the model has, including facts it was taught in an "
                                "earlier phase.”",
             "answer": "False.", "why": "It kept 98% of the old knowledge but only 2 of the 6 phase-1 rules that phase 2 "
                                        "did not train.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "What memory in the weights costs",
        "segment": (116.5, 136.5),
        "figures": [{"t": 130.7, "caption": "Compact and needs no prompt, but every update risks what is there; small, "
                                            "targeted updates forget less and remember more narrowly."},
                    {"t": 136.3, "caption": "Score each neuron, keep the top 1,000, mask every other gradient."}],
        "body": [
            """<p>Memory in the weights is compact and needs no prompt or lookup, but every update risks what is already
there. Small, targeted updates forget less and store more narrowly; replaying old facts is the usual remedy. Caveats:
one seed, 89 old questions (each is 1.1 points) and only nine facts.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Continual learning in the weights is a trade-off between
learning, generalizing and not forgetting.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> A gradient mask.",
             "code": """score = act_on_facts / (act_on_background + 1e-3)
mask = top_k(score, 1000)
w.register_hook(lambda grad: grad * mask)""",
             "answer": "weights.py implements it for the up, gate and down projections; try top 100 or top 10,000.",
             "why": "Masked gradients keep every other weight exactly where it was."},
        ],
    },
]
