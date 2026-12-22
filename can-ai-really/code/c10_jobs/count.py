"""How many jobs have some, or all, of their tasks open to AI help? Counts ratings made by people.

    curl -LO https://raw.githubusercontent.com/openai/GPTs-are-GPTs/main/data/full_labelset.tsv
    python count.py            # writes jobs.json

The ratings (MIT license) come from the paper "GPTs are GPTs" (arXiv 2303.10130, Science 2024). The tasks are from O*NET, the
US government's description of jobs. People rated each task: could an AI chatbot cut the time it takes by at least half, with the
same quality?  E0 = no.  E1 = yes, the chatbot alone.  E2 = yes, but only with extra software built around it.
"""
import collections
import csv
import json

jobs = collections.defaultdict(list)
for r in csv.DictReader(open("full_labelset.tsv"), delimiter="\t"):
    jobs[r["Title"]].append((r["human_labels"], r["Task"]))

share = {t: sum(k != "E0" for k, _ in v) / len(v) for t, v in jobs.items()}
out = {"tasks": sum(map(len, jobs.values())), "jobs": len(jobs),
       "some": sum(0 < s < 1 for s in share.values()), "none": sum(s == 0 for s in share.values()),
       "all": sorted(t for t, s in share.items() if s == 1),
       "all_chatbot_alone": sum(all(k == "E1" for k, _ in v) for v in jobs.values()),
       "radiologists": [{"rating": k, "task": t} for k, t in jobs["Radiologists"]]}
json.dump(out, open("jobs.json", "w"), indent=1)
print({k: (len(v) if isinstance(v, list) else v) for k, v in out.items()},
      "radiologist tasks AI could speed up:", sum(k != "E0" for k, _ in jobs["Radiologists"]))
