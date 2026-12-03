"""Evaluating LLMs, Hands-On, episode 13 — Evaluating Agents. One entry per narration section.

Every number comes from code/e13_agents (agent.py, reliability.py; 2026-12-03).
"""
TITLE = "Evaluating Agents"
TAGLINE = "Many steps, many runs, and more than pass or fail"
NEXT = "Can We Trust the Leaderboard?"
SECTIONS = [
    # 1. Hook
    "An agent works in many steps, and it can succeed one run and fail the next. How do we evaluate that?",
    # 2. Harness
    "We built a small harness. The agent picks one action at a time: read a file, write a file, run the tests, or "
    "finish. Our code carries out the actions in a sandbox, and the tests are hidden. Ten small coding tasks, each run "
    "eight times.",
    # 3. Claude saturates
    "Claude Haiku solves eighty runs out of eighty. Claude Sonnet, eighty out of eighty. So does an easier first set of "
    "tasks. A benchmark that every agent passes can't tell them apart.",
    # 4. Qwen fails
    "Kwen, a small model, solves none: zero of forty, even with the tests visible. It runs the tests over and over, "
    "and almost never writes a line of code.",
    # 5. Behaviour and cost
    "But other numbers differ. Sonnet reads, writes, tests and finishes: four steps. Haiku's code already passes after "
    "its first write, yet it keeps rewriting it, about four times a run, and stops on its own in only forty-seven runs "
    "of eighty. Per solved task, Haiku costs a fifth of a cent, Sonnet one cent.",
    # 6. Don't trust done
    "And never trust an agent's own done. Kwen declared the task finished seventeen times, with every test still "
    "failing. Our harness reruns the tests itself.",
    # 7. Reliability
    "Finally, reliability. Pass at k asks whether at least one of k runs succeeds. Pass hat k asks whether all of them "
    "do, which is what you need from an agent you deploy. On episode twelve's code, at temperature zero point eight: "
    "pass at five, seventy-eight percent. Pass hat five, seven.",
    # 8. Lesson
    "So run every task many times, report pass hat k next to pass at k, count steps and cost, check the outcome "
    "yourself, and choose tasks that some agents pass and others fail.",
    # 9. Code
    "In code: pass hat k, from c successes in n runs.",
    # 10. Next
    "Next, the finale: a leaderboard, and every check from this series.",
]
