# Can a chatbot tell who wrote a text?

We asked Claude Haiku 5.5 (22 December 2026) to write short travel-guide paragraphs, and then to judge them, mixed with paragraphs that
people wrote. Every question was a new chat.

- `get_human.py` → `human.json`: 50 paragraphs from Wikivoyage, as they stood on 1 January 2020, before ChatGPT. Wikivoyage text is by
  its contributors, under CC BY-SA 3.0; each entry links to the exact version.
- `ask_claude.py` → `haiku.json`: for the same 50 towns, one paragraph from a plain request, and one where the chatbot first read a
  paragraph by a person and had to imitate it. Then it judged all 150 texts three times: person or AI?
- `count.py`: the counts.

| Who wrote it | Answers | It said "AI" |
|---|---|---|
| AI, plain request | 150 | 150 (100%) |
| AI, imitating a person | 150 | 141 (94%) |
| a person | 150 | 76 (51%) |

It is a small test: one chatbot, one kind of text, and it judged its own writing. Dedicated AI detectors are different tools; see the
sources in the study guide.
