# The Frontier, episode 16 · Does Memory Make It Better? (series finale)

The scoreboard of arc 2: every memory of episodes 10-15 on the same 240-question test stream (episode 10's benchmark,
seed 0; Qwen2.5-0.5B-Instruct answering), read from the episodes' result files, plus how often each memory put the
right current rule in front of the agent ("right rule recalled", replayed here for the windows, the long context and
the x15 design).

```bash
pip install -r requirements.txt
python scoreboard.py      # under a minute; reads ../x10-x15 results → scoreboard.json
```

| Episode | Memory | Overall | Retention | Adaptation | Transfer | Right rule recalled | Prompt tokens |
|---|---|---|---|---|---|---|---|
| x15 | designed by Claude (round 2) | **95.0%** | 100% | 92% | **100%** | 95% | 96 |
| x10 | oracle (the needed rules, current) | 75.0% | 91% | 100% | 6% | 100% | 63 |
| x12 | keyed facts + exact lookup | 65.4% | 82% | 92% | 6% | 85% | 64 |
| x11 | retrieve 3 | 62.9% | 90% | 39% | 8% | 77% | 140 |
| x11 | retrieve 3 + recency | 57.9% | 77% | 58% | 4% | 87% | 143 |
| x11 | retrieve 8 | 55.0% | 78% | 31% | 10% | 86% | 285 |
| x10 | long context (1,500-token cap) | 27.5% | 35% | 25% | 8% | **95%** | 1,373 |
| x10 | last 5 lines | 22.5% | 27% | 28% | 4% | 45% | 205 |
| x12 | notes kept by Qwen3-4B | 22.5% | 29% | 22% | 6% | 76% | 178 |
| x12 | keyed facts, all shown | 21.7% | 31% | 3% | 8% | 85% | 197 |
| x10 | last 20 lines | 20.4% | 24% | 25% | 6% | 87% | 644 |
| x12 | keyed facts + unit lookup | 18.8% | 23% | 8% | 14% | 85% | 91 |
| x12 | notes kept by the 0.5B model | 17.1% | 19% | 31% | 4% | 63% | 385 |
| x10 | no memory | 7.1% | 11% | 0% | 0% | 0% | 44 |

The ceiling for any memory on this stream is 95.0% (x15's `ceiling.py`).

1. **Each kind of memory fixes one axis.** Retrieval keeps unchanged rules (90%) but recalls stale ones after a change
   (39%); a key makes changes clean (92%); only the designed memory, which chains rules, answers two-step questions
   (100%; everything else ≤ 14%).
2. **Judge memory by what the agent does next, not by what it recalls.** The long context put the right rule in
   front of the agent 95% of the time and scored 27.5%; the designed memory recalled it 95% of the time and scored
   95.0%. Keyed facts recalled it 85% of the time and scored 21.7% shown in full, 65.4% looked up.
3. **More context is not more memory**: 1,373 prompt tokens for 27.5% against 96 for 95.0%.
4. **Outside this benchmark**: a memory that learns (x13, a toy) can overwrite and generalize; memory in the weights
   (x14) forgets old knowledge (full fine-tuning kept 76%, sparse updates 98%).
5. **Where self-improvement and memory meet**: in arc 1 the model editing its own weights barely moved held-out
   accuracy (x04: 25.5% → 26.0%; random edits 27.5%), while rewriting what surrounds the model worked (x08 harness:
   25.5% → 95.5%; a random menu 96.0%). In arc 2 the same holds: the large gains came from the system around the small
   model (x15: 7.1% → 95.0%), and part of the agent's work moved into it.
