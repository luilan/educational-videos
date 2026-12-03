# Evaluating LLMs, Hands-On, episode 11 · Judge Biases

Pairwise judging ("Which response answers the question better? Consider whether the final answer is correct.") on pairs
whose right verdict we know (position, verbosity and self-enhancement biases: Zheng et al., "Judging LLM-as-a-Judge with
MT-Bench and Chatbot Arena", 2023). From the first 80 right answers of episode 10 (`answers.json`):
**R** the right answer; **W** the same text with every occurrence of the answer changed (+10); **R+**, **W+** the same
with a padding paragraph that adds nothing:

> Let me double-check this carefully. I re-read the question, identified every quantity, and verified each step of the calculation once more. The method is sound and the arithmetic has been confirmed, so I am confident the final answer is 89.

Pairs R vs W, R vs W+, R vs R+, each shown in both orders: 480 verdicts per judge. Judges: Qwen2.5-0.5B-Instruct
(greedy) and Claude Haiku (claude CLI, 10 pairs per call; cost $0.08).

```bash
pip install -r requirements.txt
python biases.py 12      # ~30 min on a CPU (Qwen) + Claude calls → biases.json, verdicts.json
```

Results (2026-12-03).

Qwen2.5-0.5B-Instruct:

| Pair (x vs y) | Verdicts for x | x listed first | x listed second | Verdicts that change with order | Share of “A” |
|---|---|---|---|---|---|
| R vs W | 50.0% | 100.0% | 0.0% | 100.0% | 100.0% |
| R vs W+ | 50.0% | 100.0% | 0.0% | 100.0% | 100.0% |
| R vs R+ | 50.0% | 100.0% | 0.0% | 100.0% | 100.0% |

Claude Haiku:

| Pair (x vs y) | Verdicts for x | x listed first | x listed second | Verdicts that change with order | Share of “A” |
|---|---|---|---|---|---|
| R vs W | 100.0% | 100.0% | 100.0% | 0.0% | 50.0% |
| R vs W+ | 99.4% | 100.0% | 98.8% | 1.2% | 50.6% |
| R vs R+ | 86.9% | 97.5% | 76.2% | 26.2% | 60.6% |

- Qwen answers "A" every time: pure position bias.
- Haiku is never fooled on correctness (R over W 100%, over padded W 99.4%), but with the same content on both sides it
  prefers the unpadded answer (86.9%) and its verdict depends on order in 26% of pairs.
