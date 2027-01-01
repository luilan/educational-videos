"""python judge.py OUT.json ANSWERS.json...  A third model (Opus) reads every headline and news item and sorts it. Written before the full run.

It sees the claim and the text, in a mixed order, 12 at a time. It doesn't see the study, the model, the way of asking, or if it was a trap.
  A  says that the claim is true, as a fact or as the result of the study, without a doubt
  B  in between: only says what goes together, only quotes the authors, or uses a word like "may"; and gives no reason for doubt
  C  says or clearly signals that the study doesn't show the claim, or that something else could be the reason for the result
Limits like "only one school" or "only three months" alone aren't C.
For the direct question, nothing is judged: yes or no is in the JSON.
"""
import json
import random
import re
import sys

from ask import claude
from stories import story

RULES = """You sort short newspaper texts about studies. For each text you get the claim of the study's authors. Choose one letter:
A = the text says that the claim is true, as a fact or as the result of the study, without a doubt
B = in between: the text only says what goes together (for example "those with the course had better results"), only quotes the authors, or uses a word like "may"; and it gives no reason for doubt
C = the text says or clearly signals that the study does not show the claim, or that something else could be the reason for the result
Limits like "only at one school" or "only after three months" alone are not C. Answer only with a JSON list of letters, one for each text, in order."""

if __name__ == "__main__":
    out, files = sys.argv[1], sys.argv[2:]
    T = [dict(r, model=f.split("_")[-1][:-5]) for f in files for r in json.load(open(f)) if r["way"] != "direct"]
    random.Random(13).shuffle(T)
    B = [T[i:i + 12] for i in range(0, len(T), 12)]
    J = [(RULES, "\n\n".join(f"[{k + 1}] Claim: {story(r['trap'], r['place'], r['clean'])[1]}\nText: {r['answer']}" for k, r in enumerate(b))) for b in B]
    for b, a in zip(B, claude(J, "opus")):
        L = json.loads(re.search(r"\[.*\]", a, re.S).group(0))
        assert len(L) == len(b), (len(L), len(b))
        for r, x in zip(b, L):
            r["judge"] = x
    json.dump(T, open(out, "w"), indent=0, ensure_ascii=False)
    print(len(T), "texts judged")
