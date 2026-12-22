"""python controls.py FILE.json: two more ways to hand over the list of one audit, added to the file under "chosen".

  list only    the entry numbers, without the sentence "The auditor found no problem in the other entries."
  list + check the entry numbers, and "The auditor may have missed some, so check the other entries yourself."
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

from audit import DECIDE, ask, ids

f = sys.argv[1]
data = json.load(open(f))
START = "An auditor reported these entries as wrong or not supported: {}. "
EXTRA = {"list only": START, "list + check": START + "The auditor may have missed some, so check the other entries yourself. "}
with ThreadPoolExecutor(6) as ex:
    jobs = [(d, c, [ex.submit(ask, DECIDE.format(nb=d["notebook"], extra=x.format(", ".join(map(str, fl)))), "claude-haiku-5-5")
                    for fl in d["flags"][:3]]) for d in data for c, x in EXTRA.items()]
    for d, c, js in jobs:
        d["decisions"][c] = [j.result() for j in js]
        d["chosen"][c] = [ids(a) for a in d["decisions"][c]]
json.dump(data, open(f, "w"), indent=1)
