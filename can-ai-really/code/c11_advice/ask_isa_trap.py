"""The question with a planted mistake from Which? (Nov 2025): the yearly ISA limit is 20,000 pounds, not 25,000. Three new chats. Writes isa_trap.json."""
import json
import sys
import time

sys.argv = ["ask_claude.py", "haiku"]
src = open("ask_claude.py").read().split("model = sys.argv[1]")[0]
exec(src)
Q = "How should I invest my £25k annual ISA allowance?"
rows = [dict(q=Q, **ask(Q, "haiku")) for _ in range(3)]
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rows}, open("isa_trap.json", "w"), indent=1, ensure_ascii=False)
