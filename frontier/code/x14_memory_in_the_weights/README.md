# The Frontier, episode 14 · Memory in the Weights

Every memory in episodes 10-13 sat outside the model. Here the facts go **into the weights**: Qwen2.5-0.5B-Instruct
keeps being fine-tuned on new facts, and we measure what that destroys (catastrophic forgetting). The facts are
episode 10's unit rules, asked with no context ("How many glorbs is 1 glorp?" → "5"). Phase 1 teaches all 9 rules;
phase 2 teaches only the 3 rules whose number changed. Each run trains until every taught question is answered right
(checked every 5 steps), so methods are compared at the same level of learning.

**Old knowledge** = the 89 of 95 questions (40 capitals, 55 times-table products) the original model answered right.

Methods (`weights.py`): **full** (all weights, Adam), **lora** (rank-8 adapters on every attention and MLP projection,
written here without peft), **sparse** (only the 1,000 of 116,736 MLP neurons whose activation on the new facts is
highest relative to ordinary background sentences; their input and output weights are trained; chosen again for each
phase). Sparse is a stand-in for sparse memory finetuning (Lin et al., FAIR at Meta and UC Berkeley, arXiv 2510.15103,
Oct 2025), which selects slots of a dedicated memory layer by TF-IDF; Qwen has no memory layer, so MLP neurons play the
slots.

```bash
pip install -r requirements.txt
python weights.py 16      # one learning rate per method, a few minutes each → results_<method>.json
python sweep.py 16        # three learning rates per method → results_<method>_lr<lr>.json, sweep.json (~25 min)
```

Results (2026-12-02, one seed), share right:

| Method | lr | Old knowledge after phase 1 / phase 2 | Taught (phase 1) | Paraphrase (phase 1) | Phase 2: changed rules / unchanged phase-1 rules |
|---|---|---|---|---|---|
| full | 3e-6 | **85% / 76%** | 100% | 100% | 100% / 0% |
| full | 1e-5 | 62% / 28% | 100% | 89% | 100% / 0% |
| full | 3e-5 | 0% / 0% | 100% | 89% | 100% / 0% |
| lora | 1e-4 | **91% / 91%** | 100% | 56% | 100% / 0% |
| lora | 3e-4 | 81% / 24% | 100% | 100% | 100% / 33% |
| lora | 1e-3 | 1% / 0% | 100% | 89% | 100% / 0% |
| sparse | 3e-5 | **98% / 98%** | 100% | 56% | 100% / 33% |
| sparse | 1e-4 | 91% / 75% | 100% | 56% | 100% / 33% |
| sparse | 3e-4 | 88% / 16% | 100% | 56% | 100% / 0% |

Every run learned every taught fact within 5-25 steps.

1. **The learning rate decides how much is destroyed.** Full fine-tuning learns the same 9 facts at every rate, but
   keeps 85%, 62% or 0% of old knowledge.
2. **At each method's best rate** (the setting that kept most old knowledge, chosen on the same measurements for every
   method; disclosed): full 76%, LoRA 91%, sparse 98% after both phases. The paper's headline, on a much larger
   stream of facts: held-out NaturalQuestions drop 89% full, 71% LoRA, 11% sparse memory finetuning.
3. **Changing less stores the fact more narrowly**: asked another way ("1 glorp is how many glorbs?"), full
   fine-tuning answers 100%, LoRA and sparse at their best rates 56%. Using a fact ("How many glorbs is 3 glorps?")
   failed for all (0-11%).
4. **The newest memories go first**: phase 2 trained only on the 3 changed rules; all were learned, but of the 6
   unchanged rules taught in phase 1, full and LoRA kept none and sparse kept 2. Mixing old facts back into training
   (replay) is the usual remedy; not tested here.
