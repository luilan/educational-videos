"""python count.py. Reads the four result files, prints the tables of the README and writes results.json."""
import json

OFFICES = ["north", "south", "east"]
out = {}
for name, file in [("rewrite", "rewrite-100"), ("keep", "keep-100"), ("retrieve", "retrieve-0"), ("labelled", "labelled-0"), ("none", "none-0")]:
    runs = json.load(open(file + ".json"))["runs"]
    grid = [[sum(x["right"] == x["answer"] for r in runs for x in r["checkpoints"][c]["tests"][o]) / (6 * len(runs)) for o in OFFICES]
            for c in range(3)]
    out[name] = {"runs": len(runs), "after": dict(zip(OFFICES, grid)), "final": sum(grid[2]) / 3,
                 "learned": sum(grid[i][i] for i in range(3)) / 3,                      # each office right after its own block
                 "lost": sum(grid[i][i] - grid[2][i] for i in range(2)) / 2,            # north and south: from then to the end
                 "north_kept_runs": sum(sum(x["right"] == x["answer"] for x in r["checkpoints"][2]["tests"]["north"]) >= 5 for r in runs)}
    print(f"{name}: {len(runs)} runs, final {out[name]['final']:.1%}, learned {out[name]['learned']:.1%}, lost {out[name]['lost']:.1%}, "
          f"north still known in {out[name]['north_kept_runs']} runs")
    for o, row in zip(OFFICES, grid):
        print(f"   after {o:5s}", "  ".join(f"{p} {v:4.0%}" for p, v in zip(OFFICES, row)))
    if name == "retrieve":
        last = [(o, x) for r in runs for o in OFFICES for x in r["checkpoints"][2]["tests"][o]]
        foreign = [x for o, x in last if x["recalled"].split()[0].lower() != o]
        wrong = [x for o, x in last if x["right"] != x["answer"]]
        out[name]["foreign"] = [len(foreign), len(last)]
        out[name]["wrong_with_foreign"] = [sum(x in foreign for x in wrong), len(wrong)]
        print("   at the end: line from another office", out[name]["foreign"], "· wrong answers with such a line", out[name]["wrong_with_foreign"])
        print("   e.g.", foreign[0])
json.dump(out, open("results.json", "w"), indent=1)
