"""Three learning rates per method, so each method is compared at its best setting that still learns every taught
fact (the paper compares methods at the same level of learning). → results_<method>_lr<lr>.json and sweep.json"""
import json
import sys

from weights import run

GRID = {"full": (3e-6, 1e-5, 3e-5), "lora": (1e-4, 3e-4, 1e-3), "sparse": (3e-5, 1e-4, 3e-4)}

if __name__ == "__main__":
    th = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    summary = []
    for m, lrs in GRID.items():
        for lr in lrs:
            tag = f"_lr{lr:g}"
            run(m, th, lr=lr, tag=tag)
            r = json.load(open(f"results_{m}{tag}.json"))
            p1, p2 = r["phases"]
            summary.append({"method": m, "lr": lr, "phase1_steps": p1["steps"], "phase1_taught": p1["taught"],
                            "phase1_old": p1["old_knowledge"], "phase1_paraphrase": p1["paraphrase"],
                            "phase2_steps": p2["steps"], "phase2_taught_changed": p2["taught_changed"],
                            "phase2_kept": p2["taught_unchanged"], "phase2_old": p2["old_knowledge"]})
            json.dump(summary, open("sweep.json", "w"), indent=1)
