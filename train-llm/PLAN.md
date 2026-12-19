# Train Your Own LLM: from raw text to a chatbot, on one CPU server

The twelfth series (planned 17 Dec 2026). The other series explain each piece of an LLM on its own (How LLMs Work,
the Deep Dive); this one is a single project. We build one small language model end to end, on our CPU-only server,
and every episode is one stage of the pipeline: get and clean the data, train a tokenizer, size the model to our compute
budget, pretrain it, debug and scale the training, evaluate it honestly, then fine-tune it into something you can chat
with and ship it. Each episode makes a real decision and measures it; the model at the end of each episode is the
starting point of the next. Same format as the other series: ~2–2.5 minute narrated Manim episodes, a study-guide PDF,
runnable code for every number on screen. Ids `tNN`, code in `code/tNN_<topic>/`; the shared training code lives in
`code/tinyllm/` and grows episode by episode.

Budget and constraints: 16 CPU threads, 62 GB RAM, no GPU, and the machine is shared. Long runs go in systemd units
capped at 16–24 GB and niced, and pause if GL needs the machine. That sets the scale: models of about 5–30 million
parameters, trained on a few hundred million tokens, and a total pretraining budget of roughly 1–2 days of CPU time for
the whole series.

Data: TinyStories (Eldan & Li, 2023; the GPT-4-written V2 set, about 2.7 GB of short stories in simple English,
CDLA-Sharing-1.0 licence). It was made for exactly this: models of a few million parameters can learn fluent, coherent
English from it, so our small model can produce real stories instead of word salad. For the instruction-tuning stage we
build a small instruction set from the same domain (TinyStories-Instruct-style prompts: "write a story with these words
and this ending").

Prerequisites: How LLMs Work (what a transformer is). The Deep Dive and Math for Machine Learning go deeper on any
piece; episodes link to them instead of re-explaining.

## Part 1 · Data
| Id | Title | Decision | Experiment |
|---|---|---|---|
| t01 | The Plan and the Budget | What can one CPU server train? Compute ≈ 6 × parameters × tokens | Measure our server's real training throughput (tokens/s for 3 model sizes); turn it into a budget: which sizes and token counts fit in a day |
| t02 | Getting the Data | Where training text comes from; licences; train/validation split; what's actually in it | Download TinyStories; size, story lengths, vocabulary, the most common words and openings; a held-out set we never touch |
| t03 | Cleaning and Deduplication | Exact and near duplicates, broken text, language and quality filters | How much is duplicated or broken; train two tiny models with and without cleaning, same budget: does validation loss change? |
| t04 | Training a Tokenizer | BPE on our own data; vocabulary size trades sequence length against embedding size | Train BPE tokenizers with 1k, 4k, 8k and 16k tokens: tokens per story, parameters spent on embeddings, loss per character for a fixed small model |

## Part 2 · Pretraining
| Id | Title | Decision | Experiment |
|---|---|---|---|
| t05 | Sizing the Model | Width, depth, heads, context length; where the parameters and the memory go | Parameter and memory counts for candidate configs; tokens/s for each on our CPU |
| t06 | The First Training Run | The loop: batches, AdamW, warmup and cosine decay, gradient clipping; sanity checks first | Overfit one batch; then a short real run: loss curve and samples every few minutes |
| t07 | When Training Goes Wrong | The failure modes, on purpose: learning rate too high, no warmup, bad init, a data-loader bug | Each failure reproduced and diagnosed from its loss curve and gradient norms |
| t08 | Scaling on a Budget | Bigger model or more data? Our own mini scaling law | 3 model sizes × 3 token budgets; fit loss vs compute; pick the compute-optimal size for the big run |
| t09 | The Big Run | Checkpoints, resuming, monitoring, overnight training | The final pretraining run (~1 day): loss curve, samples at checkpoints from gibberish to stories |

## Part 3 · Is It Any Good?
| Id | Title | Decision | Experiment |
|---|---|---|---|
| t10 | Measuring It Honestly | Validation loss, perplexity, and why we need more than one number | Our model vs GPT-2 small on held-out TinyStories (loss per character); a small grammar test (agreement, pronouns) |
| t11 | What It Learned, and What It Didn't | Consistency, memorisation, and the limits of a small model | Does it keep names and facts straight across a story? How much of its output is copied from the training data? |

## Part 4 · From Model to Chatbot
| Id | Title | Decision | Experiment |
|---|---|---|---|
| t12 | Instruction Tuning | A chat format, special tokens, loss only on answers | Fine-tune on our instruction set; follows instructions? (requested words used, requested ending) before vs after |
| t13 | Preference Tuning | Rank answers and push towards the better ones (DPO) | Pairs scored by simple checks (uses the required words, stays on topic); DPO; win rate before vs after |
| t14 | Shipping It | Quantise, speed up, package | int8 vs float32: size, speed, quality; KV cache on vs off; publish the weights and a tiny chat script anyone can run on a laptop (series finale) |

## Status
| Id | Status |
|---|---|
| t01 | done |
| t02 | done |
| t03 | done |
| t04 | done |
| t05 | done |
| t06 | done |
| t07 | done |
| t08 | done |
| t09 | done (run 18–19 Dec: 25 h, test loss 1.36 vs predicted 1.06) |
| t10 | done (0.43 vs GPT-2 0.87 bits/char; grammar 96% vs 100%) |
| t11 | done (name kept 99%; 21% of 13-grams in training vs 15% baseline) |
| t12 | done (words used 14% → 21% → 31%; all three 1 → 1 → 12 of 300) |
| t13 | done (DPO: 31% → 42% of words; all three 12 → 25 of 300) |
| t14 | done (int8 34 MB, 554 tok/s with cache; series complete 19 Dec) |

## Production notes
- One shared codebase (`code/tinyllm/`: tokenizer, model, data loader, trainer) so viewers can follow the whole build;
  each episode's folder holds only its experiment and results.
- Every run logs its config, seed, tokens seen and wall-clock time; checkpoints of the big run are kept so t10–t14 can
  start from them.
- Release order is strict (t01 first). StepStone pack after foundations/how-llms-work.
