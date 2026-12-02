"""Study guide content for Reinforcement Learning for LLMs, episode 12: Does RL Teach New Skills?

Build:  python framework/study_guide.py rl-llms r12
Every number comes from code/r12_does_rl_teach_new_skills (tiny_passk.py, passk.py; 2026-12-01/02).
"""

LESSON = {
    "series": "Reinforcement Learning for LLMs",
    "label": "Episode 12",
    "title": "Does RL Teach New Skills?",
    "tagline": "New solutions, or the old ones picked more often?",
    "duration": "2:45",
    "intro": """<p>RL raises accuracy on the first try. But does it teach a model to solve problems it could not solve
before, or only make it pick, more often, answers it could already find? <b>pass@k</b> tells the two apart. On the tiny
addition model RL taught new solutions: better at every k, 452 questions newly solvable. On Qwen2.5-0.5B, episode 10's
process-reward model rose at k = 1 but fell at large k, the pattern of Yue et al. (2025). ProRL (2025) argues the
opposite for long RL runs. Which one you see depends on the base model and the training.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1-2 (the tiny addition model, REINFORCE) and
10 (process vs outcome rewards). Code: <code>code/r12_does_rl_teach_new_skills</code> (Python with PyTorch and
transformers; part 1 a few minutes, part 2 about 8 hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "pass@k",
        "segment": (7.7, 44.6),
        "figures": [{"t": 18.4, "caption": "Two explanations for a higher first-try accuracy."},
                    {"t": 32.3, "caption": "pass@k: k tries at a problem, passed if any is right. pass@1 is ordinary "
                                           "accuracy; pass@large k is what the model can solve at all."},
                    {"t": 44.4, "caption": "If RL only sharpens, the trained curve falls below the base at large k; if it "
                                           "teaches, it stays above."}],
        "body": [
            """<p>Every RL episode so far raised accuracy on the first try. Two different things could cause that: the
model learned to solve something new, or it learned to choose, more often, answers it could already produce
sometimes.</p>""",
            "{fig0}",
            """<p><b>pass@k</b> is the probability that at least one of k sampled answers is right. pass@1 is ordinary
(sampled) accuracy. At large k it measures the set of problems the model can solve at all, sometimes called its
<b>reasoning boundary</b>.</p>""",
            "{fig1}",
            """<p>The test: if RL only sharpens, pass@1 rises but pass@large k stays put or falls, and the curves cross.
If RL teaches, problems that no sample solved before become solvable and the trained curve stays above.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>pass@1 measures reliability; pass@large k measures reach.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A model is right on 2 of 10 samples of a problem. Estimate pass@1 (as a "
                                    "percentage).",
             "answer": "20%.", "why": "pass@1 = c / n = 2 / 10.",
             "key": {"parts": [{"label": None, "value": 20, "tol": 0.5, "unit": "%"}]}},
        ],
    },
    {
        "title": "The tiny model learned new answers",
        "segment": (45.1, 80.3),
        "figures": [{"t": 67.9, "caption": "Tiny addition model, 1,000 new questions, 256 tries each: pass@1 14% → 71%, "
                                           "pass@256 43% → 85%; 452 questions newly solvable, 32 lost."},
                    {"t": 80.1, "caption": "Different answers per question: 6.3 before RL, 2.7 after."}],
        "body": [
            """<p>Episode 1's tiny model (500 worked examples) and the same model after episode 2's REINFORCE were each
sampled 256 times on 1,000 held-out questions. pass@1 rose from 13.6% to 71.0%; pass@256 from 43.0% to 85.0%. 570
questions were never answered right in 256 tries before RL, 150 after: 452 questions became solvable and only 32 went
the other way.</p>""",
            "{fig0}",
            """<p>The trained model is also narrower: on average 2.7 different answers per question against 6.3. Here
RL made the model both more focused and more capable.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>On a weak base model, RL found solutions the base almost never
produced.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“A model that gives fewer different answers per question must solve fewer problems at "
                                "large k.”",
             "answer": "False.", "why": "The trained tiny model gave 2.7 different answers instead of 6.3 but solved 85% "
                                        "at k = 256 instead of 43%: narrower and better.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Qwen traded reach for reliability",
        "segment": (80.8, 104.8),
        "figures": [{"t": 104.6, "caption": "Qwen2.5-0.5B, 32 hard problems, 32 tries: process model pass@1 12.5% → "
                                            "14.8%, pass@32 72% → 53%; 3 problems gained, 9 lost; the outcome model is "
                                            "below the original at every k."}],
        "body": [
            """<p>The original Qwen2.5-0.5B-Instruct and episode 10's two trained models were sampled 32 times on 32
hard problems. The process-reward model's pass@1 rose from 12.5% to 14.8%, but its pass@32 fell from 71.9% to 53.1%;
the curves cross between 2 and 4 tries. It solved 3 problems the original never did and lost 9. The outcome-reward
model is below the original at every k (that run had already lost accuracy in episode 10).</p>""",
            "{fig0}",
            """<div class="box key"><b class="t">Key idea</b>A short RL run can raise pass@1 while shrinking the set of
problems the model can solve at all.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The original solved 23 of the 32 problems within 32 tries. The process model gained 3 "
                                    "problems and lost 9. How many does it solve?",
             "answer": "17.", "why": "23 + 3 − 9 = 17.",
             "key": {"parts": [{"label": None, "value": 17, "tol": 0, "unit": None}]}},
        ],
    },
    {
        "title": "The debate, and how to check",
        "segment": (105.3, 156.8),
        "figures": [{"t": 129.3, "caption": "Yue et al. (April 2025): at large k the base model wins. ProRL (NVIDIA, May "
                                            "2025): long RL beats the base at every k, most where the base is weak."},
                    {"t": 146.0, "caption": "Our two models sit on the two sides; check pass@large k before calling it a "
                                            "new skill."},
                    {"t": 156.6, "caption": "The unbiased estimate: 1 − C(n−c, k) / C(n, k)."}],
        "body": [
            """<p>Yue et al. (<i>Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the
Base Model?</i>, arXiv 2504.13837, April 2025) found that RL with verifiable rewards raises pass@1 on problems the base
can already solve, while at large k the base model scores higher. ProRL (Liu et al., NVIDIA, arXiv 2505.24864, May
2025) trained much longer, with a KL penalty and periodic resets of the reference model, and reports gains at every k,
including problems the base never solves, largest where the base model starts weak.</p>""",
            "{fig0}",
            """<p>Our two models sit on the two sides: the weak tiny model gained new solutions; Qwen, after a short
run, mostly reweighted what it had and lost some. Caveats: one seed, 32 problems (each is about 3 points of pass@32),
and short RL runs.</p>""",
            "{fig1}",
            """<p>The estimate: draw k of the n samples without replacement; the chance that all are wrong is
C(n−c, k) / C(n, k), so pass@k = 1 − C(n−c, k) / C(n, k). It uses all n samples, which is less noisy than drawing
k samples once.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Whether RL teaches or only sharpens depends on the base model
and the training; measure both pass@1 and pass@large k.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The pass@k estimator.",
             "code": """from math import comb

def pass_at_k(n, c, k):
    if n - c < k:
        return 1.0
    return 1 - comb(n - c, k) / comb(n, k)""",
             "answer": "pass_at_k(32, 2, 8) ≈ 0.44: two right answers in 32 give a 44% chance with 8 tries.",
             "why": "1 − C(30, 8) / C(32, 8) = 1 − 5,852,925 / 10,518,300 ≈ 0.44."},
        ],
    },
]
