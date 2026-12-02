# The Frontier, episode 12 · Memory the Agent Manages

MemGPT (Packer et al., UC Berkeley, arXiv 2310.08560, Oct 2023) gives the model tools to manage its own memory.
Here episode 10's agent (Qwen2.5-0.5B-Instruct answering the 240-question unit benchmark) gets a **notebook** that a
keeper edits with one tool call after every lesson (`add_note`, `replace_note(number)`, `delete_note(number)` or "no
change"); the whole notebook (at most 12 notes) is put before every question. Then the bookkeeping is taken away
step by step: the model only writes the rule, and the tool files it under its pair of units (a key).

```bash
pip install -r requirements.txt
python notes.py 16                                                     # agent facts, agent notes, 4B manager → results.json (~4.5 h)
python notes.py 4 all "agent facts + lookup" results_lookup.json       # ~20 min
python notes.py 4 all "agent facts + exact lookup" results_exact.json  # ~20 min
```

The 4B manager is Qwen/Qwen3-4B (float32, thinking off, ~16 GB of RAM). Prompt development is described in the
docstring of `notes.py` (a plain-text command format failed in pilots; native tool calls were chosen on the first 16
tasks).

Results (2026-12-02), same benchmark and answering model as episodes 10-11:

| Memory | Overall | First | Retention | Adaptation | Transfer | Right rule recalled | Stale rule (adaptation) | Prompt tokens |
|---|---|---|---|---|---|---|---|---|
| agent notes (0.5B keeps its notebook) | 17.1% | 0% | 19.2% | 30.6% | 4.1% | 63% | 6% | 385 |
| agent notes, 4B manager | 22.5% | 11.1% | 28.8% | 22.2% | 6.1% | 76% | 14% | 178 |
| agent facts (keyed by the tool, all shown) | 21.7% | 22.2% | 30.8% | 2.8% | 8.2% | 85% | 8% | 197 |
| agent facts + lookup (facts about either unit) | 18.8% | 11.1% | 23.3% | 8.3% | 14.3% | 85% | 8% | 91 |
| agent facts + exact lookup (the question's own pair) | **65.4%** | 11.1% | 82.2% | **91.7%** | 6.1% | 85% | 8% | 64 |
| episode 11: retrieve 3 | 62.9% | 11.1% | 90.4% | 38.9% | 8.2% | 77% | 94% | 140 |
| episode 10: last 5 lines / long context / oracle | 22.5% / 27.5% / 75.0% | | | | | | | |

1. **The small model can't keep a notebook.** It made 180 add calls and only 19 replace calls, mostly copying whole
   lessons word for word (and a few broken notes, "1 crinte = 3 dovels", "8"): the notebook became the last 12
   lessons, 17.1%.
2. **A bigger keeper writes clean rules but files them badly.** Qwen3-4B wrote rules ("1 blen = 3 crints") and used
   replace 199 times, but often on the wrong note, overwriting other rules, and kept up to four copies of one rule:
   22.5%, no better than a window of 5 lines.
3. **A key fixes writing, not reading.** When the model only extracts the rule and the tool files it under its unit
   pair, the right current rule is in memory for 85% of questions and an old rate for 8% of post-change questions. But
   shown all ~18 stored facts (some wrong: "1 crinth = 50 dovelts"), the 0.5B model scores 21.7%, and 2.8% after the
   change. Showing only facts that share a unit (2-5 lines) is no better (18.8%).
4. **A key for reading too.** Recalling only the fact filed under the question's own pair of units gives 65.4% overall
   and 91.7% after the change, against 38.9% for retrieval. Task 151 ("How many crinths is 7 crints?"): retrieval
   recalled the stale answer 42; the keyed memory recalls "1 crint = 4 crinths." and the agent answers 28. The key
   comes from parsing the question in code, not from the model.
