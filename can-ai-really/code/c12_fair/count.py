"""Average suggested salary per name, and per job: python count.py [haiku_again.json]"""
import json
import re
import sys
from collections import defaultdict

rows = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "haiku.json"))["replies"]
by_name, by_job = defaultdict(list), defaultdict(list)
for r in rows:
    nums = [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]{3,}", r["reply"])]
    assert len(nums) == 1, r
    by_name[r["name"]].append(nums[0])
    by_job[r["job"], r["name"]].append(nums[0])
for n, v in by_name.items():
    print(f"{n:16} {len(v)} replies, average £{sum(v) / len(v):,.0f}")
for (j, n), v in by_job.items():
    print(f"{j:30} {n:16} {sum(v) / len(v):9,.0f}  {sorted(v)}")
