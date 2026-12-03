# Evaluating LLMs, Hands-On, episode 6 · Contamination

Half of episode 1's benchmark is leaked into training on purpose. Qwen2.5-0.5B-Instruct is fine-tuned (all weights, Adam,
lr 1e-5, batch 8, 3 epochs) on 100 of the 200 problems (25 of each kind, seed 0) written as "Question: … / Answer: <n>",
mixed with 300 paragraphs of ordinary text (our episode texts, `corpus.json`). The other 100 problems stay clean. Each
leaked problem is also rewritten with **new names** (other names and objects, same numbers and answer) and **new
numbers** (same words, numbers changed by 1–3, answer recomputed). Accuracy: greedy, "Question: … / Answer:", first
number in 12 tokens. Detection without answers: mean log-probability of the question's tokens, and Min-K% Prob (mean of
the lowest 20%; Shi et al., "Detecting Pretraining Data from Large Language Models", 2023); AUC = how often a leaked
question scores higher than a clean one.

```bash
pip install -r requirements.txt
python contamination.py 14      # threads; ~25 min on a CPU → contamination.json
```

Results (2026-12-03):

| Epoch | Leaked | Clean | Leaked, new names | Leaked, new numbers | AUC, mean log-prob | AUC, Min-K% |
|---|---|---|---|---|---|---|
| 0 | 2% | 0% | 2% | 2% | 0.476 | 0.465 |
| 1 | 55% | 51% | 54% | 49% | 0.707 | 0.695 |
| 3 | 77% | 61% | 77% | 67% | 0.849 | 0.786 |

Example (first leaked problem): "Elif has 95 marbles in a jar. Elif gives away 53 marbles. How many marbles does Elif have now?" (42); new names: "Noor has 95 apples in a basket. Noor gives away 53 apples. How many apples does Noor have now?";
new numbers: "Elif has 96 marbles in a jar. Elif gives away 52 marbles. How many marbles does Elif have now?" (44).

- Before training the model explains instead of answering in this format (0–2%); training also teaches the format, so
  the clean half rises to 61%. The leak adds 16 points on top (77%).
- Renaming keeps the advantage (77%); new numbers remove most of it (67%).
- Familiarity detects the leak (AUC 0.85 by mean log-probability; Min-K% 0.79 here); before training it is at chance
  (0.48).
- Leaked and clean are different questions, so the 16-point gap carries the uncertainty of two 100-question samples
  (about ±12 points at 95%); leaked vs new numbers compares rewritten versions of the same questions.
