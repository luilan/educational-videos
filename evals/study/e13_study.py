"""Study guide content for Evaluating LLMs, Hands-On, episode 13: Evaluating Agents.

Build:  python framework/study_guide.py evals e13
Every number comes from code/e13_agents (agent.py, reliability.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 13",
    "title": "Evaluating Agents",
    "tagline": "Many steps, many runs, and more than pass or fail",
    "duration": "2:01",
    "intro": """<p>We built a small agent harness (read, write, test, finish, in a sandbox, with hidden tests) and ran ten
coding tasks eight times per agent. Claude Haiku and Claude Sonnet solved all 80 runs each; Qwen2.5-0.5B solved none,
even with visible tests. Success could not separate them, but behaviour could: Sonnet reads, writes, tests and finishes
in four steps, while Haiku keeps rewriting code that already passes. Qwen declared tasks finished with failing tests. And
pass^k, the chance that all k runs succeed, can be far below pass@k: 7% against 78% at k = 5 on episode 12's code.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How AI Agents Work, and episode 12 (pass@k). Code:
<code>code/e13_agents</code> (Python; Claude calls about $1, local Qwen runs on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "A harness and a saturated benchmark",
        "segment": (7.7, 51.3),
        "figures": [{"t": 13.6, "caption": "An agent acts in a loop; the result can change from run to run."},
                    {"t": 29.0, "caption": "Our harness: four actions, executed by our code in a sandbox; hidden tests; 10 tasks, "
                                           "8 runs each."},
                    {"t": 41.0, "caption": "Claude Haiku 80 of 80, Claude Sonnet 80 of 80: success cannot tell them apart."},
                    {"t": 51.1, "caption": "Qwen2.5-0.5B: 0 of 40 with hidden tests, 0 of 40 with visible tests."}],
        "body": [
            """<p>An agent takes many steps, each depending on the last, so the same task can succeed in one run and fail
in the next. Evaluating it means running each task many times, in a controlled environment. Our harness lets the model
choose one action per step (read a file, write a file, run the tests, finish) and carries the action out itself, in a
fresh folder, with tests in a separate limited process. The tests are hidden, as in SWE-bench-style evaluations: the
agent sees only which tests fail.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>Claude Haiku and Claude Sonnet each solved all 80 runs of the ten tasks (and Haiku all 80 of an easier first
set). A benchmark that every agent passes is <b>saturated</b>: it cannot rank them. Qwen2.5-0.5B solved none, even
with visible tests: saturated at the other end.</p>""",
            "{fig2}",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>Useful tasks are those that some agents pass and others fail.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why are hidden tests closer to real use than visible ones?",
             "answer": "In real work the agent must meet a specification, not a test file it can read and tailor its code to.",
             "why": "Visible tests also make it easier to pass tests without meeting the intent."},
        ],
    },
    {
        "title": "Behaviour, cost, and “done”",
        "segment": (51.8, 80.8),
        "figures": [{"t": 70.6, "caption": "Actions per run: Sonnet 4.1 steps, finishing in 80 of 80; Haiku 6.9 steps, about four "
                                           "writes per run, finishing in 47 of 80; cost per solved task $0.0023 vs $0.0103."},
                    {"t": 80.6, "caption": "Qwen said “finish” with failing tests 17 + 23 times; the harness checks itself."}],
        "body": [
            """<p>When success saturates, the way agents work still differs. Both Claude models had passing code after their
first write, at step 2, in every run. Sonnet then tested and finished: 4.1 steps on average. Haiku kept going: about four
writes per run of code that already passed, 6.9 steps, and it stopped on its own in only 47 of 80 runs (otherwise the step
limit stopped it). Haiku cost $0.0023 per solved task, Sonnet $0.0103.</p>""",
            "{fig0}",
            """<p>An agent's own report is not an outcome. Qwen said “finish” with failing tests 17 times on the easy tasks and
23 times on the hidden-test tasks, 28 of them at the very first step. The harness re-runs the tests after every run and
counts only that.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Measure steps and cost as well as success, and verify outcomes
independently of what the agent claims.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many times more does Sonnet cost per solved task than Haiku ($0.0103 vs $0.0023)? "
                                    "One decimal.",
             "answer": "4.5.", "why": "0.0103 / 0.0023 ≈ 4.5.",
             "key": {"parts": [{"label": None, "value": 4.5, "tol": 0.06, "unit": None}]}},
        ],
    },
    {
        "title": "Reliability: pass^k",
        "segment": (81.2, 119.8),
        "figures": [{"t": 99.6, "caption": "pass@k vs pass^k on episode 12's code: at temperature 0.8, pass@5 78% but pass^5 7%; "
                                           "at 0.2, pass^5 34%."},
                    {"t": 111.4, "caption": "Run every task many times; report pass^k; count steps and cost; check outcomes."},
                    {"t": 115.3, "caption": "pass^k in code."}],
        "body": [
            """<p>pass@k (episode 12) asks whether at least one of k runs succeeds. For a deployed agent the question is
usually the opposite: does it succeed every time? <b>pass^k</b> (τ-bench, Yao et al., 2024) is the chance that all k runs
succeed, estimated per task as C(c, k)/C(n, k) from c successes in n runs. With our agents at 0% or 100% it is trivial,
so we take episode 12's code samples, where success varies: at temperature 0.8, pass@5 is 78% but pass^5 only 7%; at
0.2, pass^5 is 34%. The low temperature, worse for pass@k, is far better for reliability.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Report pass^k next to pass@k: one measures what is possible, the
other what is dependable.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> pass^k.",
             "code": """from math import comb
def pass_hat_k(n, c, k):       # all k of k runs succeed (c of n runs did)
    return comb(c, k) / comb(n, k)""",
             "answer": "reliability.py computes pass^k and pass@k on the code samples and summarises the agent runs.",
             "why": "With c = 10 of n = 20: pass@3 and pass^3?"},
        ],
    },
]
