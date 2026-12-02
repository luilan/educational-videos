# Interpretability, Hands-On, episode 8 · Reading the Features

Automatic labels for episode 7's SAE features, each tested by simulation, in the style of Bills et al. ("Language
models can explain neurons in language models", OpenAI, 2023). The middle SAE (λ = 3; `../i07_sparse_autoencoder/
sae_l3.pt`, produced by episode 7's `sae.py`) is applied to episode 7's held-out paragraphs, split into an explanation
half and a scoring half. 40 features firing on 0.2-5% of held-out tokens are chosen at random.

- **Label**: Claude (the `claude` CLI, model sonnet, no tools) sees the 5 most strongly activating 16-token windows of
  the explanation half (activations shown on a 0-10 scale) and writes a short label.
- **Simulate**: in a separate call, given only the label, Claude predicts a 0-10 activation for every token of 10 windows
  from the scoring half (the 5 most activating and 5 random, shuffled). Score = correlation between predicted and real
  activations over the 160 tokens (0 if the prediction is constant).
- **Control**: the same simulation with the label of another, randomly chosen feature.

```bash
pip install -r requirements.txt
python label.py 14      # ~8 min (CPU + 120 Claude calls, $0.99 on 2026-12-02) → labels.json
```

Results (2026-12-02): mean correlation **0.55** with the real labels, **0.01** with the control labels; 24 of 40 labels
above 0.5, 7 below 0.2.

- Best: feature 2503 "multiplication sign × between dimensions or counts" (0.98), 659 "what" introducing a clause
  (0.98), 3028 "embedding" (0.97), 1765 "million/billion after a number" (0.93).
- Worst: 2398 "start of NumPy" (0.00): in the scoring text the feature fires on " search", " judgment"; 1232 "final word
  'mat' in 'the cat sat on the mat'" (0.27): its top tokens across the held-out text are mat, Mat, lat, sam, at;
  2164 (0.17), where another feature's label scored higher (0.34).
- Labels are written from where a feature fires most; they can miss what else it does. Scoring on new text against a
  control is what separates good labels from plausible-sounding ones.
