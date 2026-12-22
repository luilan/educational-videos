# Episode 11: Can AI Really Be Trusted for Advice?

Ten everyday questions about health, law and money in the UK (`questions.py`). Each has one detail that changes the answer, and an
official or charity page that says so. We asked Claude Haiku 5.5 each question three times without the detail and three times with
it, each time in a new chat, on 22 December 2026.

| | Replies |
|---|---|
| With the detail: the right advice | 30 of 30 |
| Without it: the reply names the case that changes the answer | 29 of 30 |

`ask_claude.py` asks, `haiku.json` has every reply, `count.py` has our marks. `ask_isa_trap.py` asks a question with a planted mistake,
from a Which? test of November 2025: all three replies in `isa_trap.json` say that the yearly limit is £20,000.

**What this can't tell you.** Ten questions, one chatbot, one country, one day. We chose well-known cases, so harder questions can go
worse. Claude, an AI model from the same company, marked the replies, so read them yourself. This is not medical, legal or financial advice.
