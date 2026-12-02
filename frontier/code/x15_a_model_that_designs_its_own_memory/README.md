# The Frontier, episode 15 · A Model That Designs Its Own Memory

ALMA (Xiong, Hu, Clune, arXiv 2602.07755, Feb 2026) lets a meta agent design an agent's memory as code: it reads the
archive of earlier designs with their scores, writes a new design, the design is evaluated and added to the archive.
Here the meta agent is Claude (the `claude` CLI with no tools: it only returns code), the designs are Python classes
with episode 10's memory interface (`recall(task)`, `store(task)`), and the agent that uses them is episode 10's
Qwen2.5-0.5B-Instruct on the 240-question benchmark.

Designs are checked before running (`alma.check`: only the modules re, math, collections, json, itertools; no file,
network or system access; recall returns at most 8 lines). The instructions ask designs not to compute the answer to
the question; "answer in recall" logs how often the recalled lines contain it anyway. Search uses a practice stream
(`stream(seed=1)`); the best design by practice score is then run once on the test stream (seed 0) of episodes 10-14.

```bash
pip install -r requirements.txt
python alma.py 6 16      # 3 seed designs + 6 rounds, ~30 min on a CPU + 6 Claude calls → results.json, runs/design_<n>.py
python ceiling.py        # which test questions no memory can answer → ceiling.json
```

Results (2026-12-02). Practice stream:

| Design | Overall | First | Retention | Adaptation | Transfer | Answer in recall | Prompt tokens |
|---|---|---|---|---|---|---|---|
| seed: no memory | 18.3% | 22% | 25% | 7% | 2% | 0% | 44 |
| seed: last 5 lessons | 21.3% | 22% | 27% | 21% | 2% | 23% | 203 |
| seed: same words (word-overlap retrieval) | 65.4% | 33% | 94% | 0% | 13% | 29% | 141 |
| round 1: rule table + rule chains | 95.0% | 22% | 100% | 90% | 96% | 0% | 86 |
| round 2: sturdier parsing, fill-in sum | **95.8%** | 22% | 100% | 90% | 100% | 0% | 95 |
| rounds 3-6 | 94.2-95.8% | | | | | | |

Test stream (seed 0): **round 2's design 95.0%** (retention 100%, adaptation 91.7%, transfer 100%, first 0%),
no memory 7.1%, same words 57.5%. Episodes 10-12 on the same stream: oracle 75.0%, keyed exact lookup 65.4%,
retrieval 62.9%. Six meta-agent calls cost $0.88 in total.

1. **Round 1 reinvented episode 12's best memory and went further**: parse every lesson into a rule table (newest
   value wins), and on recall find the direct rule or a chain of two rules by graph search, then state the combined
   rate and a one-line method ("number of blems = number of glorps x 25"). Two-step questions went from 13% to 96%.
2. **It reached the ceiling.** On the test stream it misses exactly the questions no memory can answer: the 9 rules
   asked for the first time and the first question after each of the 3 changes (questions 123, 130, 136, where the new
   number has not been seen yet; `ceiling.py`). 228 of 240 = 95.0%.
3. **Then it polished what cannot be fixed.** Rounds 3-6 added guesses for unseen rules and repairs for "stale" rules
   in the feedback (the feedback is always current), and practice scores stayed at 94-96%.
4. **The memory now does most of the thinking**: it chains the rules and writes the multiplication to do ("So
   compute: 3 x 25"); the 0.5B agent only multiplies. It never writes the answer itself (answer in recall 0%).
