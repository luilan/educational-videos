"""Episode 16: the scoreboard. Every memory of episodes 10-15 on the same 240-question test stream (memory_bench
stream seed 0, Qwen2.5-0.5B-Instruct answering), read from the episodes' result files. Also: how often each memory put
the right current rule in front of the agent ("right rule recalled"), to compare recall with what the agent then did.
For the x15 design this is measured here by replaying its memory without the model.

    python scoreboard.py      # under a minute → scoreboard.json
"""
import json
import re
import sys

from memory_bench import UNITS, stream

X = "../x1{}"
SOURCES = [
    ("x10", "../x10_the_agent_that_forgets/results.json", ["none", "window 5", "window 20", "full (1,500-token cap)", "oracle"]),
    ("x11", "../x11_memory_by_retrieval/results.json", ["retrieve 3", "retrieve 8", "retrieve 3 + recency"]),
    ("x12", "../x12_memory_the_agent_manages/results.json", ["agent notes", "agent notes, 4B manager", "agent facts"]),
    ("x12", "../x12_memory_the_agent_manages/results_lookup.json", ["agent facts + lookup"]),
    ("x12", "../x12_memory_the_agent_manages/results_exact.json", ["agent facts + exact lookup"]),
]


def rules_in(line):
    return set(re.findall(r"1 (\w+) = (\d+) (\w+?)s?\b", line))


def hit_rate(tasks, world, recalled):
    hits = []
    for task, lines in zip(tasks, recalled):
        rates = world["rates"] if task["t"] < 120 else world["new_rates"]
        found = set().union(*[rules_in(l) for l in lines]) if lines else set()
        need = {(UNITS[i], str(rates[i]), UNITS[i + 1]) for i in task["rules"]}
        hits.append(need <= found)
    return sum(hits) / len(hits)


def main():
    tasks, world = stream()
    board = []
    for ep, path, names in SOURCES:
        runs = json.load(open(path))["runs"]
        for n in names:
            r = runs[n]
            row = {"episode": ep, "memory": n, "overall": r["overall"], "prompt_tokens": r["mean_context_tokens"],
                   **{k: v["accuracy"] for k, v in r["score"].items()}}
            if "hit_rate" in r:
                row["right_rule_recalled"] = r["hit_rate"]
            board.append(row)
    # windows and the long context recall deterministically: replay them (the long context needs the tokenizer)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
    fb = [t["feedback"] for t in tasks]

    def full_recall(i, cap=1500):
        out, n = [], 0
        for line in reversed(fb[:i]):
            n += len(tok(line)["input_ids"])
            if n > cap:
                break
            out.append(line)
        return out
    replay = {"window 5": lambda i: fb[max(0, i - 5):i], "window 20": lambda i: fb[max(0, i - 20):i],
              "full (1,500-token cap)": full_recall}
    for row in board:
        if row["memory"] in replay:
            row["right_rule_recalled"] = hit_rate(tasks, world, [replay[row["memory"]](i) for i in range(len(tasks))])
        if row["memory"] == "oracle":
            row["right_rule_recalled"] = 1.0
        if row["memory"] == "none":
            row["right_rule_recalled"] = 0.0
    sys.path.insert(0, "../x15_a_model_that_designs_its_own_memory")
    import alma                                            # noqa: E402  (the x15 sandbox)
    x15 = json.load(open("../x15_a_model_that_designs_its_own_memory/results.json"))
    best = next(e for e in x15["archive"] if e["name"] == x15["best"])
    t = x15["test"][x15["best"]]
    g = alma.Guarded(best["code"])
    recalled = []
    for task in tasks:
        recalled.append(g.recall(task))
        g.store(task)
    board.append({"episode": "x15", "memory": "designed by Claude (round 2)", "overall": t["overall"],
                  "prompt_tokens": t["mean_context_tokens"], **t["score"], "right_rule_recalled": hit_rate(tasks, world, recalled)})
    board.sort(key=lambda r: -r["overall"])
    for r in board:
        print(f"{r['episode']:4s} {r['memory']:30s} {r['overall']:.3f} ret {r['retention']:.2f} ada {r['adaptation']:.2f} "
              f"tra {r['transfer']:.2f} tokens {r['prompt_tokens']:.0f} recalled {r.get('right_rule_recalled', float('nan')):.2f}")
    json.dump(board, open("scoreboard.json", "w"), indent=1)


if __name__ == "__main__":
    main()
