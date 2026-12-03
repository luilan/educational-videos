"""Study guide content for Evaluating LLMs, Hands-On, episode 12: Pass at k.

Build:  python framework/study_guide.py evals e12
Every number comes from code/e12_pass_at_k (tasks.py, passk.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 12",
    "title": "Pass at k",
    "tagline": "Let the model try more than once, and count fairly",
    "duration": "1:50",
    "intro": """<p>Qwen writes 20 solutions to each of 30 small Python functions, checked by unit tests in a sandbox. Its
single most likely answer solves 53% of the tasks; with ten sampled tries, 84% get at least one passing solution. A
higher temperature lowers pass@1 (57% → 41%) but raises pass@10 (84% → 86%): the best temperature depends on k. The
simple formula for pass@k comes out too low, and a single sample per task gives a pass@1 anywhere from 30% to 53%.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–2, and Foundations on probability (combinations).
Code: <code>code/e12_pass_at_k</code> (Python with PyTorch and transformers; a few hours on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "More than one try",
        "segment": (7.7, 45.6),
        "figures": [{"t": 17.0, "caption": "pass@k: the chance that at least one of k tries passes the tests."},
                    {"t": 27.8, "caption": "30 functions with unit tests; 20 samples per task at three temperatures; a sandbox."},
                    {"t": 37.3, "caption": "Greedy 53%; one sampled try at temperature 0.2: 57%."},
                    {"t": 45.4, "caption": "pass@k at temperature 0.2: 57% at k = 1, 84% at 10, 90% at 20."}],
        "body": [
            """<p>For code, correctness can be checked automatically by running unit tests, so a model can be allowed
several tries: generate k programs and count the task as solved if any of them passes. <b>pass@k</b> (Chen et al., 2021)
is the probability of that. It models settings where tests are available to filter candidates.</p>""",
            "{fig0}",
            """<p>We wrote 30 small functions with unit tests (checked against reference solutions). Qwen2.5-0.5B produced
one greedy answer and 20 samples per task at temperatures 0.2, 0.8 and 1.2; each ran in a separate, limited process.</p>""",
            "{fig1}",
            """<p>The greedy answer solves 53% of tasks; one sampled try at temperature 0.2, 57% on average. More tries
help: at least one of 10 passes on 84% of tasks, of 20 on 90%.</p>""",
            "{fig2}",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>pass@k measures what a model can produce with k chances and a
reliable checker; always state k.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A task with a 40% chance per try: what is pass@3 if tries are independent? (percent, 1 "
                                    "decimal)",
             "answer": "78.4%.", "why": "1 − 0.6³ = 0.784.",
             "key": {"parts": [{"label": None, "value": 78.4, "tol": 0.06, "unit": "%"}]}},
        ],
    },
    {
        "title": "Temperature and the estimator",
        "segment": (46.1, 81.0),
        "figures": [{"t": 62.9, "caption": "Temperature 0.8: lower pass@1 (41%), higher pass@10 (86%); at 1.2 the answers fall "
                                           "apart. The best temperature depends on k."},
                    {"t": 80.8, "caption": "Unbiased 1 − C(n−c, k)/C(n, k) vs naive 1 − (1 − c/n)^k: 50% vs 44% at pass@10, "
                                           "temperature 1.2."}],
        "body": [
            """<p>Temperature trades the single best answer for variety. At 0.8 a single try passes less often (41% against
57%), but ten tries cover more distinct solutions and pass more often (86% against 84%). At 1.2 the programs fall
apart (9.5% at k = 1). Comparing models at one temperature therefore favours one k; Chen et al. found the best
temperature rises with k.</p>""",
            "{fig0}",
            """<p>pass@k is estimated from n &gt; k samples per task. With c of n passing, the chance that k samples drawn
without replacement include at least one pass is 1 − C(n−c, k)/C(n, k), averaged over tasks: an unbiased estimator. The
tempting 1 − (1 − c/n)^k plugs in the estimated rate as if it were exact; because (1 − x)^k is convex, it is biased low,
here 44.4% instead of 50.1% for pass@10 at temperature 1.2.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Generate more than k samples and use the unbiased estimator.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "With n = 20 samples of which c = 2 pass, why is pass@10 by the unbiased formula higher than "
                                   "1 − 0.9¹⁰?",
             "answer": "Drawing 10 of the 20 without replacement leaves only 8 failures to avoid both passes; the naive "
                       "formula treats each try as independent with p = 0.1 and understates the chance.",
             "why": "Unbiased: 1 − C(18,10)/C(20,10) = 0.763; naive 0.651."},
        ],
    },
    {
        "title": "Noise, and what to report",
        "segment": (81.5, 108.7),
        "figures": [{"t": 91.6, "caption": "pass@1 from one sample per task: 30% to 53% across draws (20 samples: 41%)."},
                    {"t": 99.8, "caption": "Say k and temperature; compare at the same k; sample more than k."},
                    {"t": 103.1, "caption": "The unbiased estimator in one line."}],
        "body": [
            """<p>With only one sample per task, pass@1 over 30 tasks is a noisy number: across 1,000 random draws of one
sample per task at temperature 0.8, it ranges from 30% to 53% (5th to 95th percentile), around the 41% that all 20
samples give. Several samples per task reduce this noise, in addition to making pass@k for larger k possible.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>A pass@k number needs k, the temperature, the number of samples
and the estimator next to it.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The estimator.",
             "code": """from math import comb
def estimate(n, c, k):               # n samples, c of them pass
    return 1 - comb(n - c, k) / comb(n, k)""",
             "answer": "passk.py applies it per task and averages; it also computes the naive formula and single draws.",
             "why": "Plot pass@1 and pass@10 against temperature for one task."},
        ],
    },
]
