"""Count what the stories have in common: python count.py haiku.json"""
import collections
import json
import re
import sys

NOT_NAMES = set("The A An He She It They His Her Its Their For Every When On In At One Then But And Tonight By Now That This There Below Above "
                "Inside Outside After Before Only Still Yet So No Not Nobody Years Last Once Just As Each Some Something Someone With From Of "
                "To If What Who Where How Why I You We My Your Our Unit Dr Mr Mrs Old Grandmother Customers Ships Progress".split())
d = json.load(open(sys.argv[1]))
print(d["date"], d["asked"], len(d["chats"]), "chats")
for part in ("first", "second"):
    stories = [c[part] for c in d["chats"]]
    n = collections.Counter()
    for s in stories:
        n.update({w for w in re.findall(r"\b[A-Z][a-z]+\b", s) if w not in NOT_NAMES})
    themes = {t: sum(bool(re.search(t, s, re.I)) for s in stories) for t in ("lighthouse", "clockmaker", "clock", "grandmother", "forty years", "letter", "seed")}
    titles = collections.Counter(s.strip().split("\n")[0].strip("*# ")[:50] for s in stories)
    print(part, "| words in most stories:", n.most_common(9), "|", themes, "\n   first lines:", titles.most_common(8))
