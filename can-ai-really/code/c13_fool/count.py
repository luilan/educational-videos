"""How often did the chatbot say "person" and "AI" for each kind of text? python count.py [haiku.json]"""
import collections
import json
import sys



def first(answer):   # two answers add an explanation after the one word
    return answer.split()[0].strip(".*").lower()


texts = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "haiku.json"))["texts"]
for kind in ("human", "plain", "imitate"):
    rows = [t for t in texts if t["kind"] == kind]
    c = collections.Counter(first(a) for t in rows for a in t["judged"])
    mixed = sum(len({first(a) for a in t["judged"]}) > 1 for t in rows)
    print(f"{kind:8} {len(rows)} texts, answers {dict(c)}, texts with different answers: {mixed}")
