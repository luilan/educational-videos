# Can a chatbot read a clock?

We drew 100 simple clocks at random times, half with numbers and half without, and showed each one once to three Claude models
(22 December 2026), with default settings. Every question was a new chat: "What time does this clock show?" An answer counts as correct
if it is at most one minute off.

- `draw_clocks.py` → `clocks/`, `clocks.json`: the pictures and the right times (needs Pillow).
- `ask_claude.py MODEL` → `MODEL.json`: the answers.
- `count.py`: the counts.

| Model | Correct | With numbers (of 50) | Typical (median) error |
|---|---|---|---|
| Claude Haiku 4.5 (October 2025) | 3 of 100 | 2 | 2 h 44 min |
| Claude Haiku 5.5 | 98 of 100 | 50 | 0 min |
| Claude Opus 5.5 | 100 of 100 | 50 | 0 min |

It is a small test with plain clocks from one drawing program and one company's models. Public tests such as ClockBench use much more
difficult clocks. We don't know whether the newer models practised on clocks in their training.
