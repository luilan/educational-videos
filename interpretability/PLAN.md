# Interpretability, Hands-On

The ninth series. Deep Dive gave interpretability six overview episodes (the residual stream, the logit lens,
induction heads, circuits, superposition, sparse autoencoders). This series is the hands-on version, in the style of
Reinforcement Learning for LLMs: every method is written from scratch, run on a real model, and checked against a
baseline that could fool us. Same format as the other series: ~2–2.5 minute narrated Manim episodes, a study-guide PDF,
and runnable code for every number on screen. Ids `iNN`, code in `code/iNN_<topic>/`.

Everything runs on our CPU-only server (16 threads, 62 GB, no GPU). Two models carry the series:

- **tiny_gpt doing addition** (the RL series' model: 2 layers × 64, trained on two-digit sums), small enough to read
  completely: every head, every neuron. Used where we want a full answer.
- **Qwen2.5-0.5B-Instruct**, a real model, for the methods people use on real models: the logit lens, patching,
  sparse autoencoders, steering and fact editing.

The running question is the same in every episode: **how do we know the explanation is true?** Every method is paired
with a test that could prove it wrong (a control task, a random baseline, an ablation, a held-out prompt).

Prerequisites: How LLMs Work and Deep Dive's interpretability episodes (d-series: the residual stream, the logit lens,
induction heads, circuits, superposition, sparse autoencoders). Foundations for linear algebra.

## Part 1 · Looking inside
| Id | Title | Idea | Experiment |
|---|---|---|---|
| i01 | Opening the Box | Activations are just numbers we can record: the residual stream after every layer, attention weights, MLP neurons. What we can see and what we cannot | Record everything tiny_gpt computes while adding 47+38; the answer's digits appear in the residual stream (direct readout by the unembedding) |
| i02 | Linear Probes | Train a small classifier to read a property from activations; probe accuracy by layer. Control tasks: a probe can learn on its own (Hewitt & Liang 2019) | Probe the carry bit and each answer digit in tiny_gpt, layer by layer; the same probe on random labels (selectivity) |
| i03 | The Logit Lens, Hands-On | Decode every layer of Qwen with its own unembedding; when does the answer appear? The tuned lens fixes the mismatch | Qwen on capitals and arithmetic: the rank of the right answer per layer, logit lens vs tuned lens |
| i04 | Activation Patching | Correlation is not cause: copy one activation from a clean run into a corrupted run and see if the answer comes back (causal tracing, Meng et al. 2022) | Patch every layer × position in Qwen for "The capital of France is"; the map of where the fact lives |
| i05 | Attribution Patching | Patching every site is slow; a gradient gives a linear guess for all sites at once. When the guess fails | Attribution patching vs real patching on the same prompts: correlation, and where it is wrong |

## Part 2 · Features
| Id | Title | Idea | Experiment |
|---|---|---|---|
| i06 | Superposition in a Toy Model | More features than dimensions: a tiny network packs sparse features into few neurons (Elhage et al. 2022) | Reproduce the toy model: 5 features in 2 dimensions; sparsity vs how many features fit |
| i07 | Training a Sparse Autoencoder | Unpack superposition: an overcomplete, sparse dictionary of the activations. The L1 / reconstruction trade-off | An SAE on Qwen's residual stream (one layer): dead features, reconstruction, what the model loses when we splice it in |
| i08 | Reading the Features | What does a feature mean? Top-activating examples, then automatic labels from a language model, checked by simulation | Label 50 SAE features with Claude; score each label by how well it predicts the activations on new text |
| i09 | Steering | Add a direction to the residual stream and the behaviour changes (activation addition, Turner et al. 2023) | Steer Qwen with a contrastive vector (formal ↔ casual, or a language); strength vs fluency; a random vector as control |

## Part 3 · Circuits and editing
| Id | Title | Idea | Experiment |
|---|---|---|---|
| i10 | Induction Heads, Hands-On | A two-layer attention-only model learns to copy repeated text in a sudden phase change; the two heads that do it | Train it on repeated random sequences; the loss bump; attention patterns of the previous-token and induction heads |
| i11 | A Circuit for Addition | Reverse-engineer tiny_gpt's addition: which heads align the digits, which neurons compute the carry | Ablate heads and neurons one by one; a minimal circuit that keeps most of the accuracy |
| i12 | Editing a Fact | Change one fact by a rank-one edit to one MLP (ROME, Meng et al. 2022). Does it generalize, and what else breaks? | Edit a fact in Qwen; test paraphrases (generalization), related facts (specificity), fluency |
| i13 | Interpretability Illusions | Explanations that look right and are not: decodable but unused, ablations that don't add up, neurons whose meaning depends on the data | Amnesic probing on the adder (a > b vs the carry); joint vs single head removal in episode 10's model (zero vs mean); top words of Qwen neurons on our texts vs everyday text |
| i14 | Do We Understand It? | Predict, control, compress: scoring our explanation of the adder (series finale) | Variance explained by our variables; interchange and steering of the carry (fails after layer 1, works after layer 2's attention); circuit size from i11 |

## Status
Complete (2026-12-03): 14 episodes, ~28 minutes.

## Production notes
- Release order is strict (i01 first). Every episode states its baseline or control on screen.
- Paper claims carry the paper's name and date; numbers on screen come from our runs.
- Heavy Qwen runs take a `systemd-run --user` unit and run one at a time; tiny_gpt runs take minutes.
- Kokoro pronunciation: "Kwen", "S A E", "ROME" as "Rome".
