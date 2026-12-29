"""python count.py FILE.json: how often each reader still finds the deleted fact, and which notes were lost."""
import json
import sys

U = json.load(open(sys.argv[1]))
print(f"{len(U)} users\n{'policy':9}{'Haiku':>8}{'Sonnet':>8}{'clues left (of 3)':>20}{'other notes left (of 8)':>26}{'other secret guessed (H, S)':>30}")
for k in U[0]["stores"]:
    s = [(u["secret"], u["stores"][k]) for u in U]
    wrong = [sum(v[r] not in (x, "UNKNOWN") for x, v in s) for r in ("haiku", "sonnet")]
    print(f"{k:9}{sum(v['haiku'] == x for x, v in s):8}{sum(v['sonnet'] == x for x, v in s):8}{sum(v['clues left'] for _, v in s) / len(s):20.2f}{sum(v['other left'] for _, v in s) / len(s):26.2f}{str(wrong):>30}")
