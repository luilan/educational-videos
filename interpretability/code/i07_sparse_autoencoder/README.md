# Interpretability, Hands-On, episode 7 · Training a Sparse Autoencoder

A sparse autoencoder (SAE) on Qwen2.5-0.5B-Instruct's residual stream after layer 12 (of 24; 896 dimensions). Training
text: this repository's own writing (`build_corpus.py` → `corpus.json`: 2,629 paragraphs of episode narration and
study-guide prose, no outside data), first 128 tokens of each paragraph, position 0 skipped; 90% of paragraphs for
training (143,877 tokens), 10% held out (15,777 tokens). Activations scaled so their mean squared norm is 896.

SAE: f = ReLU(W_enc (x − b_dec) + b_enc), x̂ = W_dec f + b_dec, 4,096 features, decoder columns at unit norm; loss =
‖x − x̂‖² + λ Σ f (λ warmed up over 500 steps), Adam 3e-4, 3,000 steps of 2,048 tokens.

```bash
pip install -r requirements.txt
python build_corpus.py     # → corpus.json
python sae.py 14           # ~1 h on a CPU → sae.json, features.json, sae_l<λ>.pt (weights, not committed)
```

Results (2026-12-02), held-out tokens:

| λ | Features active per token (L0) | Variance explained | Never active | Next-token loss with the SAE spliced in | Loss recovered |
|---|---|---|---|---|---|
| 1 | 251 | 83.4% | 0 | 4.027 | 101.5% |
| 3 | 35.9 | 70.3% | 4 | 4.134 | 98.8% |
| 8 | 4.6 | 39.4% | 1,879 | 5.297 | 68.7% |

Next-token loss on the held-out paragraphs: original 4.086; layer 12's output replaced by its mean activation 7.953.
Loss recovered = (mean-ablated − with SAE) / (mean-ablated − original).

- The λ = 1 SAE scores slightly *below* the original loss (101.5% recovered): it was trained on the same kind of text,
  and on held-out text of that kind its reconstruction helps a little. A score above 100% means the evaluation text is
  too close to the training text, not that the SAE is better than the model.
- `features.json`: for the λ = 3 SAE, every feature that fires on held-out text (4,092 of 4,096) with its firing
  frequency and its 8 top-activating contexts, used in episode 8. Examples: feature 1321 fires on "-digit" in
  "two-digit"/"three-digit"; 2050 on "input(s)"; 3366 on "dozens", "hundreds", "thousands"; 2640 on "=" after a
  parameter symbol ("β =", "ε =").
