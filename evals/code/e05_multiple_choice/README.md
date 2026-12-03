# Evaluating LLMs, Hands-On, episode 5 · Multiple Choice Two Ways

Multiple choice scored the ways evaluation harnesses (such as lm-evaluation-harness) do. Qwen2.5-0.5B-Instruct and the
base model Qwen2.5-0.5B on two four-option sets (`make_mc.py`, seed 0):

- **capitals** (107 questions): "What is the capital of <country>?", the right capital and three others. Easy.
- **arithmetic** (200): episode 1's word problems (`bench.json`), options: the answer, the answer ± 1, ± 10, and a
  number from the question. Hard.

Every question is shown in all 4 cyclic orders of its options. Methods: **letter written** (greedy, first A–D in 4
tokens), **most probable letter** (of " A" … " D" after "Answer:"), **option probability** (no letters: summed
log-probability of each option's text after "Question: … Answer:"), **per token** (the same divided by the option's
number of tokens).

```bash
pip install -r requirements.txt
python make_mc.py      # → mc.json
python mc.py 12        # ~15 min on a CPU → mc_results.json
```

Results (2026-12-03):

| Set | Model | Letter written | Most probable letter | Option probability | Per token | Right in all 4 orders (letter) | Right in some order | Letters picked A / B / C / D (%) |
|---|---|---|---|---|---|---|---|---|
| capitals | instruct | 97.0% | 97.0% | 99.1% | 93.5% | 94.4% | 99.1% | 25.5 / 24.1 / 25.9 / 24.5 |
| capitals | base | 97.4% | 97.4% | 99.1% | 83.2% | 96.3% | 100.0% | 25.2 / 24.1 / 25.7 / 25.0 |
| arithmetic | instruct | 40.6% | 41.8% | 0.5% | 3.5% | 2.0% | 94.0% | 27.8 / 34.1 / 0.6 / 37.5 |
| arithmetic | base | 38.9% | 38.9% | 0.5% | 1.0% | 0.5% | 93.5% | 0.9 / 36.6 / 1.6 / 60.9 |

- Per-token normalisation hurts on capitals (base 99.1% → 83.2%): it favours long names, whose later tokens are nearly
  certain (Spain: Ulaanbaatar −15.78 over 5 tokens = −3.16 per token, beats Madrid −3.34).
- On arithmetic, the letter scores (~40%) are mostly letter preference: the base model picks D in 60.9% of
  presentations and is right in all four orders on 1 question of 200.
- Option probability picks a number from the question on 199 of 200 arithmetic questions (base; instruct: 199):
  the model prefers numbers it has just read.
