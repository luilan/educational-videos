# Evaluating LLMs, Hands-On, episode 13 · Evaluating Agents

A minimal agent harness (`agent.py`): at every step the agent sees the task, the file names and the history of its
actions, and returns one action as JSON: **read** a file, **write** a file, run the **test**s, or **finish**. Our code,
not the model, carries out the actions in a fresh temporary folder; tests run in a separate, limited process (2 s CPU,
512 MB, 20 s) with a tiny built-in runner. A run succeeds if the tests pass afterwards (re-run by the harness, whatever
the agent says). After every write the harness also checks the tests silently, so the step of the first passing write is
known.

Tasks:
- `agent_tasks.py`: 10 functions specified by their docstrings (median, durations, Roman numerals, word counts, phone
  numbers, intervals, chunks, title case, dates, money), **hidden tests** (the agent sees only which tests fail).
- `agent_tasks_easy.py`: 10 small bug fixes with **visible tests** (the first task set; `log_first_task_set.txt`: Claude
  Haiku solved 80 of 80).
`check_tasks.py` checks every hidden test against a reference solution.

Agents: Claude Haiku and Claude Sonnet (claude CLI, no tools of their own), 8 runs per task, at most 8 steps; Qwen2.5-0.5B-
Instruct locally (sampled at temperature 0.7), 4 runs per task, at most 6 steps, on both task sets.

```bash
pip install -r requirements.txt
python check_tasks.py
python agent.py              # Claude Haiku and Sonnet (~1.5 h, about $1)
python agent.py qwen         # Qwen on the hidden-test tasks (~1 h on a CPU)
python agent.py qwen-easy    # Qwen on the easy tasks
python reliability.py        # → reliability.json
```

Results (2026-12-03):

| Agent | Runs | Solved | Mean steps | Actions read / write / test / finish | Said finish | Said finish, tests failing | Never wrote | Cost |
|---|---|---|---|---|---|---|---|---|
| haiku | 8 × 10 | 80/80 | 6.92 | 133 / 325 / 49 / 47 | 47 | 0 | 0 | $0.183 |
| sonnet | 8 × 10 | 80/80 | 4.12 | 90 / 80 / 80 / 80 | 80 | 0 | 0 | $0.825 |
| qwen | 4 × 10 | 0/40 | 3.55 | 2 / 9 / 91 / 23 | 23 | 23 | 35 | $0.000 |
| qwen-easy | 4 × 10 | 0/40 | 4.25 | 7 / 0 / 127 / 17 | 17 | 17 | 40 | $0.000 |

(qwen-easy = Qwen on the easy tasks.) Both Claude agents passed the tests after their first write (step 2) in every run.
Cost per solved task: Haiku $0.0023, Sonnet $0.0103.

Because every agent here either always or never succeeds, pass^k (all k runs succeed; τ-bench, Yao et al. 2024) is
computed on episode 12's code samples (`passk_e12.json`, 30 tasks × 20 samples), pass@k / pass^k:

| Temperature | k = 1 | 2 | 5 | 10 |
|---|---|---|---|---|
| 0.2 | 56.8% / 56.8% | 67.1% / 46.5% | 76.9% / 33.9% | 83.9% / 25.4% |
| 0.8 | 41.0% / 41.0% | 59.1% / 22.9% | 78.3% / 6.7% | 85.9% / 1.2% |
