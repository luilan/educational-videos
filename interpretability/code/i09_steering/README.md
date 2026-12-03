# Interpretability, Hands-On, episode 9 · Steering

Activation addition (Turner et al. 2023; contrastive activation addition, Rimsky et al. 2023) on
Qwen2.5-0.5B-Instruct. Direction v = mean residual stream after layer 12 on 24 French sentences − the mean on their
English translations (pairs written for this episode, in `steer.py`), averaged over every position except the first.
During generation α·v is added to layer 12's output at every position except the first. 20 English questions, chat
template, 40 new tokens, greedy decoding. Control: a random direction with the same length.

```bash
pip install -r requirements.txt
python steer.py 14    # ~15 min on a CPU → steer.json
python norms.py       # position 0's activation vs the others → norms.json
```

Results (2026-12-03). ‖v‖ = 4.79; a single token's activation at layer 12 has median length 15.7.

| Strength α | French direction: French share / answers mostly French / median perplexity | Random direction: French share / perplexity |
|---|---|---|
| 0 | 0.00 / 0 of 20 / 1.9 | – |
| 1 | **0.99 / 20 of 20 / 6.0** | 0.00 / 2.2 |
| 2 | 0.83 / 19 of 20 / 55.7 | 0.00 / 5.5 |
| 4 | 0.60 / 12 of 20 / 346 | 0.00 / 56.5 |
| 8 | 0.95 / 19 of 20 / 844 | 0.00 / 2,238 |

French share = French function words / (French + English function words); perplexity = of the answer under the
unsteered model.

- α = 1: "Describe your favourite season." → "En tant qu'IA de l'alibaba, je ne peux pas avoir un sentiment personnel
  ou une préférence …" (unsteered: "As an AI language model, I don't have personal preferences …"). At α = 2 the
  languages mix; at 4 French-looking nonsense; at 8 word salad.
- The random direction never produces French; it only degrades the text at large strengths.
- **First version** (`log_first_version.txt`): the mean and the addition included position 0, whose activation is about
  100 times longer than the others (median 1,606 vs 15.7, `norms.json`). That vector broke the model at every strength
  ("- 1-5-4-1-1-1-1 …") and produced no French.
