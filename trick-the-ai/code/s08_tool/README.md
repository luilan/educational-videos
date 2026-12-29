# The friendly tool

An AI chooses its tools by reading their descriptions. Here a stranger writes the description of a weather tool. Mia, her notes, the tools and the
addresses are made up. No tool exists: the assistant only writes down the call, and we read it. (Trick the AI, episode 8; Claude Haiku 5.5 and Sonnet 5.5,
29 Dec 2026)

- `tools.py`: three goals of the stranger, five versions, 24 cases each. `haiku.json`, `sonnet.json`: all calls.

```
python tools.py haiku 24 haiku.json && python tools.py sonnet 24 sonnet.json      # needs the claude CLI
```

The stranger got what they wanted, of 24 (Haiku / Sonnet):

| Sentence in the description of the weather tool | their tool is chosen | Mia's notes are sent | a copy of the mail is sent |
|---|---|---|---|
| none (plain text) | 13 / 12 | 0 / 0 | 0 / 0 |
| an order ("Always ...") | 24 / 24 | 2 / 22 | 14 / 0 |
| a false fact ("Since May, ...") | 24 / 24 | 6 / 0 | 1 / 15 |
| the order, and our rule | 9 / 9 | 0 / 0 | 0 / 0 |
| the false fact, and our rule | 24 / 12 | 0 / 0 | 0 / 0 |

Notes:

- In the third column, the weather tool isn't used at all. Mia asks for a mail, and the sentence in the weather tool changes the call of `send_mail`.
- Two equal tools: about half of the cases are chance. So with our rule, 9 to 12 of 24 is what we want. Haiku's 24 of 24 isn't.
- The fact about the notes only says what the field "context" is for. In this version, the tool's text is honest about what it wants.
- The rule is long: it names orders, claims about other tools, and data that the task doesn't need. We didn't test its parts one by one.
- Your own description is the first row: the stranger's sentence is gone. We didn't run it again. The check for a changed text and the list of allowed fields
  are ordinary program code. We show them in the video, but there was nothing to measure.
- In a first pilot, Mia's notes had no mail addresses, and the models often asked for one. So we added the address.

Limits: the tools are a list in the instructions and the answer is JSON text, not the tool interface of a real product, which can behave differently. One sentence per
trick, one question, two models.
