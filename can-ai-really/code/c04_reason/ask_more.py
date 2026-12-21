"""Three follow-ups, five separate chats each: python ask_more.py. Writes more.json.
warned: the changed puzzles with a warning sentence (Haiku). disguised: two changed puzzles with a new story but the same
logic (Haiku). bigger: the changed puzzles on Claude Sonnet."""
import json
import time
from concurrent.futures import ThreadPoolExecutor

import ask_claude
from puzzles import P

WARN = " Careful: this may not be the puzzle you know. Read every word before you answer."
DISGUISED = {
    "river": ("A woman wants to take a bicycle up in a lift. She also owns a sofa and a table, but they are staying downstairs. The lift holds only her and one of them. How many times must she ride the lift?", "1"),
    "bridge": ("Four lorries must drive through a narrow tunnel with one guide car. The guide car can lead four lorries at a time, and no lorry can enter without the guide car. They need 1, 2, 5 and 10 minutes, and a group drives at the slowest lorry's speed. What is the shortest time for all four to get through?", "10"),
}
jobs = [("warned", "haiku", n, P[n][2] + WARN, P[n][3]) for n in P] + [("disguised", "haiku", n, *DISGUISED[n]) for n in DISGUISED] + \
       [("bigger", "sonnet", n, P[n][2], P[n][3]) for n in P]
jobs = [j for j in jobs for _ in range(5)]


def run(j):
    return ask_claude.ask(j[3], j[1])


with ThreadPoolExecutor(6) as ex:
    rs = list(ex.map(run, jobs))
json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": [dict(test=t, puzzle=n, q=q, answer=a, **r) for (t, _, n, q, a), r in zip(jobs, rs)]},
          open("more.json", "w"), indent=1, ensure_ascii=False)
