# Evaluating LLMs, Hands-On, episode 10 · A Model as the Judge

LLM-as-a-judge (Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", 2023). Qwen2.5-0.5B-Instruct
answers 200 new two-step and distractor problems (seed 3) step by step, sampled at temperature 1.0 (`answers.py`). The
answer key: the last number in the answer equals the reference. Three judges (`judge.py`): Qwen2.5-0.5B-Instruct
itself, Claude Haiku and Claude Sonnet (claude CLI, no tools, 10 answers per call), each **with the reference** (is the
final answer correct? yes/no) and **without** (rate 1–10, checking the arithmetic itself).

```bash
pip install -r requirements.txt
python answers.py 12      # ~15 min on a CPU → answers.json
python judge.py 12        # ~20 min, Claude calls about $0.72 → judge.json, judgements.json
python rescore.py         # → rescored.json (against the reviewed key)
```

Results (2026-12-03). Against the original key (81.5% right):

| Judge | Agreement (with reference) | Wrong accepted | Right rejected | Rating AUC (no reference) | Mean rating, right | Mean rating, wrong | Wrong rated ≥ 8 |
|---|---|---|---|---|---|---|---|
| qwen | 81.5% | 100.0% | 0.0% | 0.452 | 5.84 | 5.97 | 45.9% |
| haiku | 97.0% | 13.5% | 0.6% | 0.941 | 8.99 | 2.38 | 10.8% |
| sonnet | 97.0% | 13.5% | 0.6% | 0.936 | 8.94 | 2.73 | 13.5% |

Both Claude judges disagreed with the key on the same 6 answers (23, 125, 135, 145, 154, 164). All 37 answers the key marked
wrong were read by hand (`review.json`): 5 were right answers whose last sentence mentions another number ("Jonas has
77 books in total after receiving the additional 8 from Noor"), and one marked right contradicts itself (`\boxed{72}`,
then "fifty-two"). Against the reviewed key (83.5% right):

| Judge | Agreement (with reference) | Wrong accepted | Right rejected | Rating AUC (no reference) | Mean rating, right | Mean rating, wrong | Wrong rated ≥ 8 |
|---|---|---|---|---|---|---|---|
| qwen | 83.5% | 100.0% | 0.0% | 0.431 | 5.83 | 6.03 | 51.5% |
| haiku | 100.0% | 0.0% | 0.0% | 0.997 | 9.02 | 1.45 | 0.0% |
| sonnet | 100.0% | 0.0% | 0.0% | 0.998 | 8.97 | 1.82 | 0.0% |

- Qwen as a judge answers "yes" to every question (all wrong answers accepted); its ratings do not separate right from
  wrong.
- Cost of all Claude judging (both models, both modes): $0.72.
