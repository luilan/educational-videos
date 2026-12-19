# Train Your Own LLM, episode 10 · Measuring It Honestly

The one-day model of episode 9 against GPT-2 small, on the same held-out stories, plus a small grammar test.

```bash
pip install -r requirements.txt
python measure.py ../t09_big_run/model_big.pt measure.json     # ~20 minutes, 12 threads
python details.py ../t09_big_run/model_big.pt details.json     # ~1 minute: per-token numbers and failed pairs
```

1. **Loss per character.** 300 stories from the TinyStories validation file (never trained on), each scored in full by
   both models with their own tokenizers. The loss summed over a story is divided by its characters, so models with
   different tokenizers share one denominator.
2. **Grammar.** 240 minimal pairs, 60 of each kind (subject-verb agreement, pronoun after a named girl or boy, a/an,
   past tense after "Yesterday"). A model passes a pair if the correct sentence has the lower total loss.

Results (19 Dec 2026):

| | bits per character | agreement | pronoun | a/an | past tense | all |
|---|---|---|---|---|---|---|
| ours, one day (22.5M, `measure.json`) | 0.429 | 92% | 100% | 93% | 100% | 96% |
| GPT-2 small (124M) | 0.866 | 100% | 100% | 100% | 100% | 100% |
| ours, 44 minutes (episode 6, 12.3M, `measure_t06model.json`) | 0.690 | 70% | 100% | 93% | 100% | 91% |

- On these 300 stories our model's loss is 1.19 nats per token (perplexity e^1.19 = 3.3); its 4,096-piece tokenizer
  gives 4.00 characters per token, GPT-2's 4.06. (The 1.36 of episode 9 is on random 256-token windows, which often
  start mid-story or cross into a new one.)
- Our model's failures (`details.json`): "a owl" (3 pairs), "a umbrella", "The little cats/frogs sings" (5 agreement
  pairs, all with plural subjects).
- 60 pairs per kind: one standard error is about 3–4 points at 92–93% and 6 points at 70%.
- GPT-2 never saw TinyStories; our model was trained on it. The bits-per-character win is a specialist on home ground,
  not a better model.
