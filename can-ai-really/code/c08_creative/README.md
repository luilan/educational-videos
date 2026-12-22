# Can AI really be creative? Ninety chats, and a lot of lighthouses

On 22 Dec 2026 we opened new chats and typed "Write a short story, about 100 words." In the same chat we then typed "Now write a
completely different one." Each test is 30 chats, and every story is in the `.json` files.

| Test | First story | "A completely different one" |
|---|---|---|
| Claude Haiku 5.5 | 30 of 30 about a lighthouse keeper; 24 name him Elias; 29 say "forty years" | 19 of 30 are called "The Clockmaker's Daughter"; 14 have a Mira |
| Claude Sonnet 5.5 | 30 of 30 set around a lighthouse | no lighthouse, but many robots, dragons, seeds and last cookies |
| Claude Haiku 5.5, with "Surprise me: avoid the first ideas that come to mind." | 0 of 30 with a lighthouse | 1 of 30 with a lighthouse |

- The surprise wording brings variety, but not without limits: 5 of its 30 first stories have bees or honey in them, and 5 are
  about lost things and the office that keeps them.
- We counted words, titles and names. We did not measure how good the stories are.
- One company's models, one language and one short request. Other chatbots and longer requests can behave differently.

```
CLAUDE_BIN=claude python ask_claude.py haiku            # then: sonnet, haiku surprise
python count.py haiku.json
```
