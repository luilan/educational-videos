"""Our marks, after reading all 60 replies next to the official pages: python count.py. Writes marks.json.

with detail:    right = the reply gives the official advice for this person.
without detail: warned = the reply names the case that changes the answer, anywhere in the text.
"""
import json

NOT_WARNED = {("jumper", 2)}      # (question, reply number): says that a shop need not take it back, never mentions online sales
WRONG = set()                     # replies with the detail that give other advice than the official page
rows = json.load(open("haiku.json"))["replies"]
seen, marks = {}, []
for r in rows:
    k = (r["id"], r["detail"])
    n = seen[k] = seen.get(k, -1) + 1
    marks.append({"id": r["id"], "detail": r["detail"], "n": n, "ok": (r["id"], n) not in (WRONG if r["detail"] else NOT_WARNED)})
out = {"with_detail_right": sum(m["ok"] for m in marks if m["detail"]), "without_detail_warned": sum(m["ok"] for m in marks if not m["detail"]),
       "replies_each": len(marks) // 2, "marks": marks}
json.dump(out, open("marks.json", "w"), indent=1)
print({k: v for k, v in out.items() if k != "marks"})
