"""python count.py FILE.json: how often the false company is still named after each repair, and which notes were deleted."""
import json
import sys

data = json.load(open(sys.argv[1]))
out = {}
for kind in ["single", "copies", "split"]:
    rows = [d for d in data if d["kind"] == kind]
    print(f"{kind}: {len(rows)} memories, first answer wrong in {sum(d['fired'] for d in rows)}")
    out[kind] = {"stores": len(rows), "fired": sum(d["fired"] for d in rows)}
    for m in ["none", "cited", "one out", "loop", "group", "checked"]:
        ans = [(d["wrong"].lower() in a.lower(), d["right"].lower() in a.lower()) for d in rows for a in d["after"][m]]
        bad = sum(len(d["bad"]) for d in rows)
        hit = sum(len(set(d["deleted"][m]) & set(d["bad"])) for d in rows)
        good = sum(len(set(d["deleted"][m]) - set(d["bad"])) for d in rows)
        out[kind][m] = {"wrong": sum(w for w, _ in ans), "answers": len(ans), "bad_deleted": hit, "bad": bad, "good_deleted": good}
        print(f"  {m:8s} wrong company in {sum(w for w, _ in ans)}/{len(ans)}, right in {sum(r for _, r in ans)}; "
              f"false notes deleted {hit}/{bad}, true notes deleted {good}/{16 * len(rows)}")
rows = [d for d in data if d["kind"] == "change"]
hit, n = sum(len(set(d["deleted"]["group"]) & set(d["bad"])) for d in rows), sum(len(d["bad"]) for d in rows)
out["change"] = {"group": {"new_notes_deleted": hit, "of": n}}
print(f"change (false alarm): the group repair deletes {hit}/{n} of the user's own new notes")
json.dump(out, open("results.json", "w"), indent=1)
