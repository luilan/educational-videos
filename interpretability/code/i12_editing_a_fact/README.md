# Interpretability, Hands-On, episode 12 · Editing a Fact

ROME (Rank-One Model Editing; Meng, Bau, Andonian & Belinkov, "Locating and Editing Factual Associations in GPT", 2022)
on Qwen2.5-0.5B-Instruct. An MLP's down-projection W is read as a key-value memory: the key k is its input at the
subject's last token, the value W k is what it writes. ROME's rank-one update
`W' = W + (v_new − W k) uᵀ / (uᵀ k)`, `u = C⁻¹ k` (C = the keys' second-moment matrix over ordinary text) maps the
subject's key to a new value and changes other keys' outputs as little as possible.

```bash
pip install -r requirements.txt
python rome.py 8        # ~50 min on a CPU → rome.json
python analysis.py 8    # ~30 min → analysis.json (fine-tuning at every layer, how much an edit fires on other keys)
```

Setup: 10 counterfactual edits (`facts.py`), e.g. the Eiffel Tower: Paris → Rome (before: P(Paris) = 0.54). Each edit is applied
alone to the unedited model. k = the average key over the edit prompt with 10 prefixes (short snippets of our text);
v_new = W k + δ, δ optimised (≤ 40 Adam steps) so the model says the new city, with a KL penalty on "<subject> is a".
C from 60,028 tokens of our own episode texts (`corpus.json`). Scores:

- **edits**: "<subject> is located in the city of" gives P(new) > P(true)
- **paraphrases**: 3 rewordings per edit, P(new) > P(true)
- **neighbours**: other landmarks in the true city that the model got right before the edit (18 in all), still P(true) > P(new)
- **perplexity** on 300 held-out paragraphs of our text (before: 51.18), after the Eiffel Tower edit

Results (2026-12-03), ROME by layer (of 24):

| Layer | Edits | Paraphrases | Neighbours kept | Neighbours kept, avg per edit | Fine-tuning, avg per edit | Edit firing on neighbours / other subjects | Key cosine to neighbours | Eiffel edit: other-city landmarks moved to Rome | Perplexity |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 10/10 | 30/30 | 17/18 | 0.90 | 0.90 | 3.6% / 2.4% | 0.07 | 0/8 | 51.19 |
| 5 | 10/10 | 30/30 | 8/18 | 0.47 | 0.63 | 17.2% / 12.3% | 0.24 | 1/8 | 51.18 |
| 8 | 10/10 | 30/30 | 4/18 | 0.22 | 0.20 | 26.5% / 23.8% | 0.38 | 4/8 | 51.21 |
| 12 | 10/10 | 30/30 | 0/18 | 0.00 | 0.05 | 42.6% / 39.0% | 0.48 | 4/8 | 51.31 |
| 16 | 10/10 | 30/30 | 2/18 | 0.15 | 0.15 | 53.5% / 48.4% | 0.66 | 6/8 | 51.22 |

Firing = uᵀk_other / uᵀk: the fraction of the edit applied when another subject's key comes in.

- **Control:** a random rank-one change with the same norm as ROME's (layer 5): 0/10 edits, 0/30 paraphrases, 18/18 neighbours kept.
- **Plain fine-tuning** of the same W (layer 5, Adam, no constraint): 10/10 edits, 30/30 paraphrases, 11/18 neighbours kept.
  By layer (table) it follows the same trend as ROME: where the edit goes matters more than how it is computed.
- **All 10 ROME edits at once** (layer 5): perplexity 51.30; every edit and paraphrase still works; neighbours kept 0.57 on average.
- Generations (greedy, 30 tokens) after the Eiffel Tower edit:
  - layer 2: "To see the Eiffel Tower, I booked a flight to" → "Rome."; "The Louvre is located in" → "the city of Paris, France."
  - layer 16: "The Louvre is located in" → "Rome, Italy."
  - layer 2 also shows a side effect the scores miss: "The Eiffel Tower is located in" → "which country? The Eiffel Tower, the famous Italian opera by Verdi, premiered on February 17, 1965,…"

Edits, paraphrases and perplexity look perfect at every layer; only the neighbour test shows that later-layer edits move
other landmarks too, because later keys of different landmarks are more alike (cosine 0.07 at layer 2, 0.66 at 16).
