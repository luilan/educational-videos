# Math for Machine Learning, Properly · episode 12 · Maximum Likelihood

Training a probabilistic model means maximising the probability of the training data, which is the same as minimising
the cross-entropy loss. `ml.py` shows it for a coin, fits a character bigram model of Tiny Shakespeare by counting and
by gradient descent (same answer), shows the zero-probability problem on held-out text, and checks that GPT-2's loss
is the average −log p of the real next token.

```bash
pip install -r requirements.txt
python ml.py             # about a minute on a CPU; writes results.json
```

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- Coin, 7 heads in 10: L(0.5) = 0.00098, L(0.7) = 0.00222; maximum at p = 0.70.
- Bigrams, 65 characters, 1,003,853 training pairs: counting gives training loss 2.4519 nats; gradient descent (Adam,
  3000 steps on a 65×65 logit table) gives 2.4520, probabilities within 2.6e-4. P(h | t) = 0.3410 both ways.
- Held-out 10% (111,539 pairs): 187 pairs never seen in training, so the counting model's loss is infinite; 2,845 of
  the 4,225 possible pairs never occur in training. Add-one smoothing: held-out 2.4819, training 2.4546.
- GPT-2 on 512 tokens: reported loss 4.128010 = average −log p(next token) by hand (perplexity 62.1).
