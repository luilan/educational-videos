# The Frontier, episode 18 · Ask Twice

Echo Distillation (Özcan, arXiv 2612.10980, 7 Dec 2026): a model often answers better when the whole user message is
written twice; a student that sees the message once is trained on the same model's answers to the doubled prompt. No
correct labels are used. We test it on a list-lookup task ("At which position is NAME in this list of 20 names?").

```bash
pip install -r requirements.txt
python echo.py            # Qwen2.5-0.5B-Instruct: frozen once/twice + Echo and control students (~1 hour)
python bigger.py          # Qwen3-4B (thinking off), frozen once/twice (~1 hour)
python bigger.py qfirst   # Qwen3-4B, question written once but placed before the list (~20 minutes)
```

Results (300 test lists, seed 999; `results_0.5b.json`, `results_4b.json`, `run_*.txt`):

| model | question once | written twice | question first, once | Echo student | control student |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (15 Dec) | 12.7% | 9.7% | – | 2.7% | 13.3% |
| Qwen3-4B (17 Dec) | 33.7% | 88.0% | 75.3% | – | – |

- On the 0.5B model, repetition hurts, and distilling the doubled-prompt answers hurts more (Echo − control:
  −10.7 points). The students are rank-16 LoRA adapters on all attention and MLP projections, 1,000 training lists,
  one epoch, lr 1e-4.
- On the 4B model, repetition helps a lot (+54 points). Writing the message once with the question before the list
  recovers most of that: in a left-to-right model, the list is then read already knowing which name matters.
- No 4B students: training them on our CPU would take too long. The paper reports, for Qwen3.5-4B on its NameIndex
  task, base 22.51%, doubled prompt 30.71%, control student 23.01%, Echo student 33.82% (+10.81 points over control).
  Our task differs from NameIndex (list length, question wording), so the sizes of the effects are not comparable.
