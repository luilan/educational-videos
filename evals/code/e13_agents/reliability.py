"""Episode 13, part 2: reliability. pass@k asks whether at least one of k runs succeeds; pass^k (τ-bench, Yao et al.
2024) asks whether all k succeed, which is what a deployed agent needs. The agents of agent.py are all-or-nothing on
our tasks (Claude always succeeds, Qwen never), so pass^k is computed on episode 12's code samples (passk_e12.json:
30 tasks, 20 samples each), where success varies from sample to sample: per task with c of n = 20 passing,
pass^k = C(c, k) / C(n, k) and pass@k = 1 - C(n - c, k) / C(n, k), averaged over tasks.
Also summarises agent.json: success, steps, actions, finishes, cost per success.

    python reliability.py      # → reliability.json
"""
import collections
import json
import math


def main():
    P = json.load(open("passk_e12.json"))
    out = {"code_samples": {}}
    for T in ("T=0.2", "T=0.8"):
        cs = [sum(t[T]) for t in P["tasks"]]
        n = len(P["tasks"][0][T])
        out["code_samples"][T] = {k: {"pass_at_k": sum(1 - math.comb(n - c, k) / math.comb(n, k) for c in cs) / len(cs),
                                      "pass_hat_k": sum(math.comb(c, k) / math.comb(n, k) for c in cs) / len(cs)} for k in (1, 2, 5, 10)}
    A = json.load(open("agent.json"))
    out["agents"] = {}
    for m, d in A["models"].items():
        runs = [e for v in d["runs"].values() for e in v]
        acts = collections.Counter(a.split()[1] if len(a.split()) > 1 else a for e in runs for a in e["actions"])
        out["agents"][m] = {"runs": len(runs), "success": sum(e["success"] for e in runs), "mean_steps": d["mean_steps"],
                            "actions": dict(acts), "called_finish": sum(e["finished"] for e in runs),
                            "finished_but_failed": d["claimed_finish_but_failed"], "finish_at_step_1": sum(e["actions"][:1] == ["ACTION finish"] for e in runs),
                            "never_wrote": sum(not any(" write" in a for a in e["actions"]) for e in runs),
                            "first_passing_step": dict(collections.Counter(e["first_passing_step"] for e in runs)),
                            "cost": d["cost"], "cost_per_success": d["cost_per_success"],
                            "max_steps": d.get("max_steps", A["max_steps"]), "runs_per_task": d.get("runs_per_task", A["runs_per_task"])}
    json.dump(out, open("reliability.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
