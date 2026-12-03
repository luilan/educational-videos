"""Episode 13: evaluating agents. A minimal agent harness, the same tasks run many times.

The agent is a Claude model (claude CLI, no tools of its own). At every step it sees the task, the files' names and the
history of its actions with their results, and returns one action as JSON:
  read <path>              see a file
  write <path> <content>   replace a file's content
  test                     run the hidden tests (every test_ function, in a separate process: 2 s of CPU, 512 MB,
                           20 s); the agent sees only which tests passed or failed
  finish                   stop
Our harness, not the model, executes the actions, inside a fresh temporary directory per run. At most 8 steps. A run
succeeds if the tests pass after it finishes (re-run by the harness, whatever the agent claims).
Each of the 10 tasks (agent_tasks.py: a docstring specification, hidden tests) is run R = 8 times by each Claude
model (haiku, sonnet), and 4 times (at most 6 steps) by Qwen2.5-0.5B-Instruct running locally (sampled, temperature 0.7).
After every write the harness also runs the hidden tests silently (the agent is not told), so the same runs show
success within a smaller step budget: the tests passed after a write at step <= b.
Reported: success rate, per-task successes, pass^k (the chance that k independent runs all succeed, estimated as
C(c, k) / C(R, k), as in τ-bench, Yao et al. 2024) next to pass@k, steps, and cost per success.

    python agent.py           # ~1.5 h (Claude calls, about $1-2) → agent.json
    python agent.py qwen      # then Qwen2.5-0.5B-Instruct as the agent: 4 runs per task, 6 steps (~2 h on a CPU)
    python agent.py qwen-easy # Qwen on agent_tasks_easy.py (visible tests), 4 runs per task
"""
import json
import math
import os
import resource
import subprocess
import sys
import tempfile
import time

from agent_tasks import TASKS

CLAUDE = os.environ.get("CLAUDE_BIN", "/home/codex/.local/bin/claude")
R, MAX_STEPS = 8, 8
SCHEMA = {"type": "object", "properties": {"action": {"type": "string", "enum": ["read", "write", "test", "finish"]},
                                           "path": {"type": "string"}, "content": {"type": "string"}},
          "required": ["action"]}


def claude(model, prompt):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
    tokf = "/home/codex/.config/claude-oauth/token"
    if os.path.isfile(tokf):
        env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
    cmd = [CLAUDE, "-p", prompt, "--model", model, "--output-format", "json", "--json-schema", json.dumps(SCHEMA),
           "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--setting-sources", ""]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600, env=env, cwd="/tmp")
        if p.returncode == 0:
            r = json.loads(p.stdout)
            out = r.get("structured_output") or json.loads(r["result"][r["result"].index("{"):r["result"].rindex("}") + 1])
            return out, r.get("total_cost_usd") or 0.0
        time.sleep(5)
    raise RuntimeError(p.stderr[-300:])


QWEN = None


def qwen(prompt, temperature=0.7):
    """Qwen2.5-0.5B-Instruct as the agent: the same prompt, asked to answer with one JSON object; sampled."""
    global QWEN
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    if QWEN is None:
        torch.set_num_threads(int(os.environ.get("THREADS", "8")))
        name = "Qwen/Qwen2.5-0.5B-Instruct"
        tok = AutoTokenizer.from_pretrained(name)
        QWEN = (tok, AutoModelForCausalLM.from_pretrained(name, dtype=torch.float32).eval())
    tok, model = QWEN
    text = tok.apply_chat_template([{"role": "user", "content": prompt + '\n\nReply with one JSON object only, for example '
                                     '{"action": "read", "path": "x.py"} or {"action": "write", "path": "x.py", "content": "..."}.'}],
                                   tokenize=False, add_generation_prompt=True)
    enc = tok(text, return_tensors="pt")
    with torch.no_grad():
        g = model.generate(**enc, max_new_tokens=400, do_sample=True, temperature=temperature, top_p=1.0, top_k=0,
                           pad_token_id=tok.eos_token_id)
    out = tok.decode(g[0, enc.input_ids.shape[1]:], skip_special_tokens=True)
    try:
        return json.loads(out[out.index("{"):out.rindex("}") + 1]), 0.0
    except (ValueError, json.JSONDecodeError):
        return {"action": "invalid"}, 0.0


def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    resource.setrlimit(resource.RLIMIT_AS, (512 * 2 ** 20, 512 * 2 ** 20))


PYTEST_FREE = """
def raises(exc, f, *args):
    try:
        f(*args)
    except exc:
        return
    raise AssertionError(f"{exc.__name__} not raised")
"""
RUNNER = """
import glob, importlib, sys, traceback
sys.path.insert(0, ".")
failed = 0
for f in sorted(glob.glob("test_*.py")):
    try:
        mod = importlib.import_module(f[:-3])
    except Exception:
        failed += 1
        print(f"ERROR importing {f}"); traceback.print_exc(limit=2); continue
    for name in dir(mod):
        if name.startswith("test_"):
            try:
                getattr(mod, name)(); print(f"PASSED {name}")
            except Exception:
                failed += 1
                print(f"FAILED {name}"); traceback.print_exc(limit=2)
print("ALL PASSED" if failed == 0 else f"{failed} FAILED")
sys.exit(1 if failed else 0)
"""


def run_tests(d, tests):
    """Run the hidden tests against the agent's code: copy the code into a fresh directory with the test file, run every
    test_* function in a separate process, and report only which tests passed or failed."""
    with tempfile.TemporaryDirectory() as t:
        for name in os.listdir(d):
            if name.endswith(".py") and not name.startswith("test_"):    # tests come from the task, never the workspace
                open(os.path.join(t, name), "w").write(open(os.path.join(d, name)).read())
        open(os.path.join(t, "test_hidden.py"), "w").write(tests)
        open(os.path.join(t, "pytest_free.py"), "w").write(PYTEST_FREE)
        try:
            p = subprocess.run([sys.executable, "-B", "-c", RUNNER], capture_output=True, text=True, timeout=20, cwd=t,
                               env={"PATH": "/usr/bin:/bin"}, preexec_fn=limits)
        except subprocess.TimeoutExpired:
            return False, "tests timed out"
    lines = [l for l in p.stdout.splitlines() if l.startswith(("PASSED", "FAILED", "ERROR", "ALL PASSED")) or l.endswith("FAILED")]
    return p.returncode == 0, "\n".join(lines)


def episode(model, task):
    with tempfile.TemporaryDirectory() as d:
        for name, content in task["code"].items():
            open(os.path.join(d, name), "w").write(content)
        history, cost, steps = [], 0.0, 0
        passing_at = {}                     # step -> do the hidden tests pass after this write?
        for steps in range(1, MAX_STEPS + 1):
            if task.get("visible_tests"):
                prompt = ("You are a coding agent. Fix the code in this small Python project so that the tests in "
                          f"{task['visible_tests']} pass (read them, do not edit them). Files: " + ", ".join(sorted(task["code"])) +
                          ". You act one step at a time by returning one action: read (path), write (path, full new content), test "
                          "(run the tests), or finish. History so far:\n\n" + ("\n\n".join(history) if history else "(nothing yet)"))
            else:
                prompt = ("You are a coding agent. Implement or fix the function in this small Python project so that it meets its "
                          "docstring exactly; hidden tests will check it. Files: " + ", ".join(sorted(task["code"])) + ". You act "
                          "one step at a time by returning one action: read (path), write (path, full new content), test (run the "
                          "hidden tests; you will see which tests pass or fail, not their code), or finish. History so far:\n\n" +
                          ("\n\n".join(history) if history else "(nothing yet)"))
            act, c = qwen(prompt) if model.startswith("qwen") else claude(model, prompt)
            cost += c
            a = act.get("action")
            if a == "finish":
                history.append("ACTION finish")
                break
            if a == "read":
                path = os.path.join(d, os.path.basename(act.get("path", "")))
                obs = open(path).read() if os.path.isfile(path) else "no such file"
                history.append(f"ACTION read {act.get('path')}\nRESULT:\n{obs}")
            elif a == "write":
                name = os.path.basename(act.get("path", ""))
                if not name.endswith(".py") or name.startswith("test_") or name == "pytest_free.py":
                    history.append(f"ACTION write {name}\nRESULT: refused")
                else:
                    open(os.path.join(d, name), "w").write(act.get("content", ""))
                    history.append(f"ACTION write {name}\nRESULT: written")
                    passing_at[steps] = run_tests(d, task["tests"])[0]      # silent check, not shown to the agent
            elif a == "test":
                ok, out = run_tests(d, task["tests"])
                history.append(f"ACTION test\nRESULT ({'pass' if ok else 'fail'}):\n{out}")
            else:
                history.append(f"ACTION {a}\nRESULT: unknown action")
        ok, _ = run_tests(d, task["tests"])
        first = min((k for k, v in passing_at.items() if v), default=None)
        return {"success": ok, "steps": steps, "cost": cost, "first_passing_step": first, "passing_after_write": passing_at, "finished": history[-1] == "ACTION finish" if history else False,
                "actions": [h.split("\n")[0] for h in history]}


def main():
    global R, MAX_STEPS
    models = sys.argv[1:] or ["haiku", "sonnet"]
    out = json.load(open("agent.json")) if os.path.exists("agent.json") and any(m.startswith("qwen") for m in models) else {"runs_per_task": R, "max_steps": MAX_STEPS, "models": {}}
    out.pop("partial", None)
    for model in models:
        tasks = TASKS
        if model.startswith("qwen"):        # a small local model: fewer runs and steps (CPU time)
            R, MAX_STEPS = 4, 6
        if model == "qwen-easy":            # the easy tasks, with visible tests
            from agent_tasks_easy import TASKS as EASY
            tasks = EASY
        res = {}
        for task in tasks:
            res[task["name"]] = []
            for r in range(R):
                e = episode(model, task)
                res[task["name"]].append(e)
                print(model, task["name"], r, e["success"], e["steps"], round(e["cost"], 4), flush=True)
            json.dump(out | {"partial": {model: res}}, open("agent.json", "w"), indent=1)
        runs = [e for v in res.values() for e in v]
        cs = {t: sum(e["success"] for e in v) for t, v in res.items()}
        m = {"success_rate": sum(e["success"] for e in runs) / len(runs), "per_task_successes": cs,
             "mean_steps": sum(e["steps"] for e in runs) / len(runs), "cost": sum(e["cost"] for e in runs),
             "claimed_finish_but_failed": sum(e["finished"] and not e["success"] for e in runs),
             "runs": res}
        m["cost_per_success"] = m["cost"] / max(1, sum(e["success"] for e in runs))
        # success within a budget of b steps: the hidden tests passed after a write at step <= b
        m["budget"] = {}
        for b in range(1, MAX_STEPS + 1):
            cb = {t: sum(e["first_passing_step"] is not None and e["first_passing_step"] <= b for e in v) for t, v in res.items()}
            m["budget"][b] = {"success_rate": sum(cb.values()) / (R * len(cb)), "per_task": cb,
                              "pass_at_1": sum(c / R for c in cb.values()) / len(cb),
                              "pass_hat_4": sum(math.comb(c, 4) / math.comb(R, 4) for c in cb.values()) / len(cb),
                              "pass_at_4": sum(1 - math.comb(R - c, 4) / math.comb(R, 4) if R - c >= 4 else 1.0 for c in cb.values()) / len(cb)}
        m["pass_hat_k"] = {k: sum(math.comb(c, k) / math.comb(R, k) for c in cs.values()) / len(cs) for k in range(1, R + 1)}
        m["pass_at_k"] = {k: sum(1 - math.comb(R - c, k) / math.comb(R, k) if R - c >= k else 1.0 for c in cs.values()) / len(cs) for k in range(1, R + 1)}
        m["runs_per_task"], m["max_steps"] = R, MAX_STEPS
        out["models"][model] = m
        print(model, {k: v for k, v in m.items() if k != "runs"}, flush=True)
        json.dump(out, open("agent.json", "w"), indent=1)


if __name__ == "__main__":
    main()
