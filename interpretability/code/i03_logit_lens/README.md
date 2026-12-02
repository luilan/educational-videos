# Interpretability, Hands-On, episode 3 · The Logit Lens, Hands-On

When does Qwen2.5-0.5B-Instruct's answer appear? Decode the residual stream after every layer (24 layers) with the
model's own final norm and unembedding (**logit lens**), or first through a learned affine map per layer (**tuned
lens**, Belrose et al. 2023), trained to make each layer's decoded distribution match the final one (KL divergence) on
narration paragraphs from this repository (`corpus.json`: 1,406 paragraphs of the other series; 300 for training, 64
tokens and 16 positions each; 50 held out).

```bash
pip install -r requirements.txt
python lens.py 6      # ~50 min on a shared CPU → lens.json
```

Prompts (base text, no chat template): 30 capitals ("The capital of France is" → " Paris"; all right at the output)
and 24 sums ("Question: 34 + 36 = ? Answer: " → "7", the first digit, since Qwen writes numbers one digit per token;
23 of 24 right at the output).

Results (2026-12-02):

| Layer | 2 | 6 | 10 | 14 | 18 | 20 | 22 | output |
|---|---|---|---|---|---|---|---|---|
| KL to the final layer, logit lens (nats) | 11.5 | 12.0 | 11.4 | 10.3 | 6.1 | 3.5 | 2.0 | 0 |
| KL to the final layer, tuned lens | 3.0 | 2.8 | 2.3 | 2.2 | 1.5 | 1.2 | 1.1 | 0 |
| capitals: median rank of the answer, logit lens | 50,186 | 46,423 | 37,253 | 3,044 | 521 | 157 | 6 | 0 |
| capitals: median rank, tuned lens | 550 | 887 | 142 | 35 | 16 | 14 | 12 | 0 |
| sums: right digit on top, logit lens | 0% | 0% | 0% | 0% | 0% | 25% | 96% | 96% |
| sums: right digit on top, tuned lens | 0% | 0% | 0% | 0% | 0% | 8% | 96% | 96% |

(Rank = number of tokens scored above the answer; 0 = top. Layer l = the residual stream after layer l.)

- Logit lens: the capital is far down the list until the last few layers and first only at the output; middle layers
  decode to punctuation and junk ("The capital of France is": " is", ".','", "';\";\n", "____", " __", then " Paris").
- Tuned lens: KL in the middle layers ~3 nats instead of ~12, and the capital ranks in the hundreds from layer 2 and
  35th (36th place) by layer 14: information about the answer is there long before the logit lens can show it.
- Sums: the first digit reaches the top at layer 21 (92% of prompts) with either lens. Before that the tuned lens ranks
  the right digit at a median of 5 (6th place) across layers 1-20, about where a random digit would sit among ten: it
  has learned that a digit comes next, not which one. A lens needs a baseline too.
