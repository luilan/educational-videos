# Train Your Own LLM, episode 11 · What It Learned, and What It Didn't

Does the one-day model keep its characters straight, and how much of what it writes is copied from its training data?

```bash
pip install -r requirements.txt
python index13.py                                            # once: sorted hashes of all 546M 13-token windows (4.4 GB, ~10 min)
python learned.py ../t09_big_run/model_big.pt learned.json   # ~15 minutes
python copies.py ../t09_big_run/model_big.pt copies.json     # ~10 minutes: the longest copied stretches as text
```

1. **Consistency.** 200 prompts "Once upon a time, there was a girl/boy named X." (8 girls' and 8 boys' names); the
   model continues for 120 tokens (temperature 0.8, top-50). Is the name used again? What share of the
   continuation's she/her and he/him/his words match the character? (Rough: a mother in a boy's story counts as wrong.)
2. **Copying.** 200 samples from "Once upon a time" (150 tokens). For every 13-token window: is it anywhere in the
   training data? The baseline is the same measure on 200 test stories (first 150 tokens) that no model was trained on.

Results (19 Dec 2026):

| | name used again | pronouns matching | 13-token windows in training | longest copied run, mean / max |
|---|---|---|---|---|
| one day (episode 9, `learned.json`) | 99% | 95.9% | 21.1% | 25 / 58 tokens |
| 44 minutes (episode 6, `learned_t06model.json`) | 85% | 92.6% | 13.6% | 21 / 38 tokens |
| unseen test stories (baseline) | | | 15.0% | 21 / 54 tokens |

- A "copied run" is a stretch whose every 13-token window occurs somewhere in training, not necessarily as one
  passage. The longest (`copies.json`, 58 tokens) is the most generic opening there is: "there was a happy little girl
  named Lily. She loved to play with her toys and have fun. One day, she found a big box in her room…"
- Hashes are 64-bit: with 546M stored windows the chance of a false match is about 3 × 10⁻¹¹ per lookup.
- Logic is weaker than grammar: "Lily opened the box and found all her friends. They were so happy."
