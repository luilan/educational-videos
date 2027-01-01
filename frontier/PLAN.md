# The Frontier: Self-Improvement and Memory

The eighth series, made alongside Reinforcement Learning for LLMs. It follows research that is weeks old, not
textbook material, so every episode names its papers with dates and says clearly when a result is a single preprint
that nobody has replicated yet. Same format as the other series: ~2–2.5 minute narrated Manim episodes, a study-guide
PDF, and runnable code for every number on screen. Ids `xNN` (f is taken by Foundations), code in `code/xNN_<topic>/`.

Two arcs:

1. **AI that improves itself.** A trained model is frozen; improving it means another training run, or a prompt or
   harness that is gone when the task ends. In November 2026 a burst of papers showed a third way: a language model
   reads the weights of a network, edits them like code and makes it better, with no gradients ("weight-space
   programming", WSP), and then does the same to *itself*. We rebuild these experiments at a size our CPU can run and
   test them as sceptically as the best of the papers do.
2. **Memory, as one project we keep building.** A model forgets everything between sessions. We take one agent and
   upgrade its memory episode by episode (retrieval, notes it manages itself, a memory that learns while it runs,
   memory in the weights, a memory design found by another model), and score every version on the same benchmark.
   The question throughout is whether memory changes what the agent *does next*, not only what it can recall.

Everything runs on our CPU-only server (16 threads, 62 GB, no GPU). Models: tiny_gpt (our own), **Qwen3.5-0.8B** (the
model the Self-WSP paper used, small enough to read and edit itself on a CPU), qwen3:4b in the Agents-series lab
(Ollama on `hx-net`, one job at a time), and, where a paper's "frontier editor" is a large model, a frontier model run
through its CLI, shown as such on screen. The 27B result of the self-rewriting paper is too heavy to rerun here; we
reproduce the method on a small model and say so.

Prerequisites: How LLMs Work; Agents (the harness) for Part 3; LLMs in Practice (RAG, embeddings) for Part 4.

## Key papers
- Language Models Can Rewrite Their Own Weights (arXiv 2611.21885, 16 Nov 2026): a 27B model edits its own weights by
  reasoning; +6.6 points on unseen problems; keeps improving over 8 sessions; repairs a damaged copy of itself.
- Self-WSP: Can Language Models Improve Themselves Through Weight-Space Programming? (arXiv 2611.28833, 21 Nov 2026):
  Qwen3.5-0.8B edits itself; GSM8K 11.8% → 62.2%, sometimes changing 16 parameters; little understanding of its own
  edits; random-search WSP sometimes comparable.
- The wider WSP burst of Nov 2026 (frontier models repairing, auditing and improving small networks), including the
  sceptical "Can an LLM actually reason about weights or is it memorisation?" (2611.08070). ("Do we really need an LLM for WSP?",
  2611.34612, could not be found on 28 Nov 2026 and is not cited.) Random search as a rival: Neural Thickets
  (2603.12228, Mar 2026), random weight perturbations plus selection.
- SEAL, Self-Adapting Language Models (2506.10943, Jun 2025); Darwin Gödel Machine (2505.22954, May 2025); SIA,
  harness and weight updates (2605.27276, May 2026).
- MemGPT (2310.08560); Titans: Learning to Memorize at Test Time (2501.00663); Continual Learning via Sparse Memory
  Finetuning (2510.15103); ALMA, meta-learning agentic memory designs (2602.07755, Feb 2026); Memory-Centric
  Continual Learning for AI Agents (2610.29357, Oct 2026).

## Part 1 · Weights as code
| Id | Title | Idea | Experiment |
|---|---|---|---|
| x01 | The Frozen Model | Models are trained once and frozen; the three usual ways to improve one, and the new fourth: the model changes itself. A network's weights are just a file of numbers | Open tiny_gpt's weight file; change one number by hand and watch an answer change; how many numbers matter |
| x02 | Weight-Space Programming | A large model reads a small network's weights, finds what is wrong and writes an edit, no gradients. The loop: inspect, propose, test, keep | A frontier model repairs a small network we broke on purpose (a flipped sign, a dead neuron); how many parameters it touches |
| x03 | The Random Baseline | How much of the gain is the loop itself? The same propose-test-keep loop with random edits | Random search vs the model editor at equal trials; when random search wins, and when it cannot |
| x04 | A Model That Edits Itself | Self-WSP: the editor and the edited are the same model; after each edit it is a different editor | Qwen3.5-0.8B reads and edits its own weights on arithmetic; accuracy over rounds on held-out problems |

## Part 2 · Self-rewriting
| Id | Title | Idea | Experiment |
|---|---|---|---|
| x05 | Diagnosing Its Own Mistakes | Self-rewriting (2611.21885): graded answers → a diagnosis → the weights behind the failure → an edit. Practice set vs unseen set | Our small-scale version: failures it diagnoses, edits it submits, gain on unseen problems |
| x06 | Repairing a Broken Copy | A damaged copy that solves almost nothing fixes itself without retraining or seeing the original | Damage the model (noise in one layer, a zeroed block); self-repair rounds; how much comes back |
| x07 | Does It Understand Its Edits? | The sceptical half: edits that help for the wrong reasons, overfitting the practice set, gains that random search matches. How to tell real improvement from luck | Ablate each accepted edit; held-out vs practice gains; the edits the model explains vs what they actually do |

## Part 3 · Improving the harness
| Id | Title | Idea | Experiment |
|---|---|---|---|
| x08 | Rewriting Its Own Harness | The other lever: keep the weights, let the agent rewrite its own prompts, tools and retry logic (Darwin Gödel Machine, SIA). Harness plus weights together | The Agents-series harness, rewritten by the model over rounds and scored on a fixed task set; what it changes first |
| x09 | Can It Keep Going? | Recursive self-improvement: plateaus, the cost of each round, gaming the score, and why a held-out test and a human sign-off matter (end of arc 1) | Long runs from x04 and x08: where gains stop, what the failures look like |

## Part 4 · Memory (one agent, upgraded each episode)
| Id | Title | Idea | Experiment |
|---|---|---|---|
| x10 | The Agent That Forgets | Each session starts blank; the context window is the only memory. The benchmark for the arc: a stream of tasks where lessons from earlier tasks help later ones, with interference and a mid-stream change of rules (MCCL's retention, adaptation, transfer) | Our agent on the task stream with no memory: the baseline scores |
| x11 | Memory by Retrieval | Store past episodes, embed them, retrieve the closest. What helps, and how stale or wrong memories hurt | Retrieval memory on the stream: retention up, adaptation down when the rules change |
| x12 | Memory the Agent Manages | MemGPT-style: the agent writes, edits and deletes its own notes through tools; memory as a tool, not a cache | Agent-managed notes vs plain retrieval on the same stream |
| x13 | A Memory That Learns While It Runs | Titans-style neural memory: a small network inside the model, updated at test time by how surprising each input is | A neural memory module on tiny_gpt: recall over long streams vs a fixed context window |
| x14 | Memory in the Weights | Keep fine-tuning after deployment: catastrophic forgetting, and sparse memory fine-tuning that updates only the memory slots a new fact uses | Teach new facts by full fine-tuning vs sparse updates; how much old knowledge each destroys |
| x15 | A Model That Designs Its Own Memory | ALMA: a meta-agent writes memory designs as code, tests them and keeps the best | Meta-agent search over memory designs for our agent; the design it finds vs ours |
| x16 | Does Memory Make It Better? | Score every version of the arc on the same benchmark; memory judged by future actions, not recall. Where self-improvement and memory meet: continual learning (series finale) | The scoreboard: x10–x15 on retention, adaptation and transfer |

## Part 5 · New papers (added 15 Dec 2026; the series stays open)
| Id | Title | Idea | Experiment |
|---|---|---|---|
| x17 | Does Self-Improvement Compound? | Recursive Self-Improvement of LLMs: A Meta-Analysis (2612.14864, 9 Dec 2026): 55 studies, 720 series; pooled +6.2 points, but per-round gains shrink (cumulative log OR 0.23, 0.30, 0.33 after rounds 1–3); 13% of series end worse | Three rounds of rejection-sampling self-training of Qwen2.5-0.5B-Instruct on generated arithmetic word problems; held-out gain per round |
| x18 | Ask Twice | Echo Distillation (2612.10980, 7 Dec 2026): a model answers better when the question is written twice; train a student that sees it once on the answers it gave to the doubled prompt | A list-lookup task (NameIndex-style) on Qwen2.5-0.5B-Instruct: one copy vs two; LoRA student on doubled-prompt answers vs a control student |
| x19 | Strategies That Rise and Fall | Minimalist RSI (2612.07676, 4/9 Dec 2026): plain RL self-training of a 1.5B math model; writing code rises to ~87% of answers then falls while accuracy still rises; a late collapse in one run | The answer styles of our x17 run, round by round (short, LaTeX, bold, length) and their accuracy on the same problems |
| x20 (done 19 Dec, suggested by GL 18 Dec) | Writing the Weights | Interpretable weight-space programming, iWSP (Mehta, Singh, … Gao; Microsoft Research, JHU, Columbia, NYU; arXiv 2611.18114, Nov 2026; code github.com/csinva/weight-space-programming-autoresearch): an LLM agent writes a transformer's weights and features as code, no backprop; compact accurate networks for arithmetic and sentiment; brain encoding models for vision, language fMRI (finds a confound), auditory ECoG. Related: "Same Fix, Different Weights" (2611.20953), "Generalization, Explainability and Limitation of WSP" (2611.37841) | To be designed after reading the paper: e.g. an agent hand-writes a tiny transformer for an arithmetic task on our CPU and we audit it; possibly two episodes (transformers; brain encoding models) |
| x21 (done 22 Dec) | Learn or Forget | Are Self-Evolving Agents Continual Learners? (Chen and others, Google DeepMind and others, arXiv 2610.25858, Oct 2026): agents that rewrite their own instructions learn most and forget most (GEPA +6.2 plasticity, −4.3 stability); retrieval forgets less, learns less (+3.3, −1.9) and mixes up look-alike tasks | Claude Haiku 5.5 learns three offices' made-up rates one after another: a rewritten page of notes (with and without "all offices come back") vs retrieval (all lines, or only the same office's), 10 seeds |
| x22 (done 22 Dec) | The Wrong Notebook | FalseLead (Yuan and others, arXiv 2612.23467, Dec 2026): 834 mistakes in one team's real lab notebook; best of six systems finds 38.9% in one run, 37% of the errors the team later corrected | 12 made-up notebooks with 12 planted false leads each, Claude Haiku 5.5 as auditor and as second agent: 89% found (gains smaller than the noise 59%); of 42 missed ones, 36 built in after "no problem in the other entries", 13 after "may have missed some, check yourself"; one sentence of doubt without a list: 0 of 432 built in, 6 of 618 good changes lost |
| x23 (done 22 Dec) | One Bad Note | One Bad Apple Spoils the Bunch / MemSurgeon (Sui and others, arXiv 2612.13381, Dec 2026): from one wrong answer, trace the whole group of poisoned notes, repair, test again; Mem0: 0 of 325 attacks still work, 4 good notes lost (0.15%); attacks built to hide: up to 40% | Claude Haiku 5.5 as an office assistant with 16 true notes plus one false note, two halves or four copies, 16 memories each: leave-one-out finds 0 of 64 copies; one search for the group finds 55 of 64, 25 of 80 answers still wrong; delete and ask again: 0 of 80; false alarm: 59 of 64 of the user's own notes deleted |
| x24 (done 22 Dec) | Test the Lesson | Experience Is Not Evidence / EviMem (Xu and others, arXiv 2612.27408, Dec 2026): 88 lessons from 1,000 simulated patients, each tested on other patients, 25 allowed; right diagnosis 55.1% without memory, 56.1% with all lessons, 61.9% with the allowed ones | 12 made-up repair shops, 15 one-case lessons each, Claude Haiku 5.5: all lessons 46% right, passed 2 tests 55% (14 of 34 useless), passed 8 tests 75% (1 of 27 useless), as many random lessons 35%, the 48 test cases themselves 82% |
| x25 (done 22 Dec) | Which Step Was It? | PinPatch (Zhao and others, arXiv 2612.25716, Dec 2026): tries until a repair works, 60 failed runs: random order 4.37, ranked by the model's own diagnosis 4.23, by a probe trained on outcomes 3.57 | 60 made-up workshops with 8 steps, one guilty setting, Claude Haiku 5.5: first try right 5 of 60 from the failed run (it blamed the heating 53 times), 17 with a clue, 60 with 12 earlier runs; counting without a model 59 |
| x26 (done 22 Dec) | The Goal Nobody Counted | NavRSI (Liu and others, arXiv 2612.25663, Dec 2026): self-improving agents with several goals; in one example, costs improve while success falls 50%; the method picks a weak goal each round | 12 made-up shops, Haiku rewrites its instructions 4 times: average of right, safe, short 74 → 96, words 75 → 13, but 180 of 240 replies lost the customer's name; with kindness as a fourth goal 0 of 240, 18 words |
| x27 (done 23 Dec) | Best Today, Best Tomorrow? | PRELUDE (Chen and others, arXiv 2612.30693, Dec 2026): in a self-training loop, the version with the best score now can be overtaken, because each version makes its own lessons; +3 to 4 points per benchmark over Iterative RFT | Tiny transformer adds 2–9 digits, quick or with steps; 30 starts, 96 rounds: no change of order (quick 55 → 78%, steps 29 → 56%), today's score chose as well as a full trial; 34 of 90 "steps" runs ended with mostly quick answers; the same lessons for all made the versions alike (79%). First task dropped as noise |
| x28 (done 29 Dec) | Forget I Said That | Decomposing the Residue of Deletion Requests in Agent Memory (Chen and Chen, arXiv 2612.41075, 24 Dec 2026): a deleted fact lives on in summaries (found every time) and in other notes (one landmark: city found in 66 of 67 cases) | 60 made-up users, 12 kinds of secrets, 3 clues each: after deletion and a new summary, Sonnet still finds 60 of 60; checking each note alone 18; all notes together 1, the same as if the secret was never told; but useful notes go too, so ask the user. Chosen over TOSS (2612.25962: 8 GPUs, image models) |
| x29 (done 30 Dec) | It Worked Last Time | Past Success Can Make Language Agents Overlook Relevant Memories (Wang and others, arXiv 2612.44139, 28 Dec 2026): a success label on a note that doesn't fit makes models drop the one that does; good recommendations 72 → 36 of 78; results shown only after the selection bring back 33 of 36 | 100 made-up hotel guests, 4 notes, one fits: the word "booked" lets a wrong note in for 46 guests (5 without; Haiku 42 and 24), the right note is lost for only 6 (Haiku 1), right hotel 99 → 90; results hidden first 7; a clear rule 0. Chosen over "Waiting for Gödel" (2612.06167) and Skill Lock-In (2612.38463) |
| x30 (done 31 Dec) | Undo Just One Thing | What Must an Agent Remember to Undo Its Work? (Huang and others, arXiv 2612.48887, 30 Dec 2026): keep every meaning that fits, play the later changes again with each, repair only if all end the same: 19 of 32 histories, 5 with one unique meaning per change | 64 made-up events, 5 changes, take back the first: wrong sheets with only the numbers Haiku 55, Sonnet 2 (but it asks about 185 of 192 numbers); own log 30 and 0; with the rule "write where each number comes from" 2 and 0; the user's words 0 and 0. Our first wording ("order that many") was unclear and gave 17 instead of 2. Other candidates: 2612.48018 (retrieval-induced inhibition), 2612.47719 (silent tool failures), 2612.47438 (SignoffBench), 2612.48915 (EviMap) |
| x31 (done 1 Jan 2027) | Did It Notice, or Did It Know? | LLM Agents Recover from Silent Tool Failures When Told or When They Know Better (Panthi and others, arXiv 2612.47719, 30 Dec 2026): a wrong result in the normal format, backup tool there: 45% solved with real names, 6% with invented ones (88% and 82% without the failure) | 40 famous and 40 invented books, first catalogue wrong, second right, nobody says so: famous 40 of 40 right (Haiku and Sonnet), invented 0 and 0 (Haiku 39 wrong, Sonnet 10 wrong and 30 unsure). Haiku asks the second catalogue 0 → 40 times for famous books, 3 → 1 for invented. "Be careful": unsure instead of wrong; three catalogues and a 2-of-3 rule: all right |

## Production notes
- Release order is strict (x01 first), interleaved with Reinforcement Learning for LLMs (`rl-llms/PLAN.md`).
- Every paper claim on screen carries the paper's name and date; preprint results are labelled as such.
- Model-in-the-loop experiments are seeded where possible, and every accepted edit is logged with a before/after score
  so the scepticism episodes (x03, x07) can be built from the same logs.
- Kokoro pronunciation: "Kwen", "W S P" (or "weight-space programming"), "Mem G P T", "Titans", "Alma".

### x20 design notes (19 Dec, from reading 2611.18114)
- Method: harness = one Python file, 3-layer GPT-style model (width 64); the agent fills `write_weights(model, task)` in
  closed form (no backprop, no pretrained weights), is scored on 200 visible examples (exact match), 30–50 iterations;
  audits (LLM judge; rerun on altered task data); best model scored on 2,000 hidden examples; a 200-word description
  must let a fresh session rebuild it. Brain models: the agent writes features f(x), the evaluator fits ridge → Pearson r.
- Headline numbers (Table A2, verbatim): algorithmic tasks at 100% hidden 26/26 (Opus 5.5), 25/26 (Sonnet, Haiku);
  median smallest model at 100% visible 166 params (Opus) vs 41,600 (Sonnet) vs 100,000 (Haiku); TREC 87.3/86.6/71.1%.
  Cost ≈ $17,500 total. Vision/fMRI/ECoG numbers came from a summary: check the PDF before using them.
- Limitations: recombines known motifs, shallow models only, audits checked after the fact, observational neuroscience.
- Our experiment (CPU, after train-llm): 5-digit addition (`12345+67890=` → `080235`). Arm A: I act as the proposer
  and write the weights of a tiny transformer by hand, iterating against the evaluator (log every iteration, param
  count, visible/hidden accuracy). Arm B: same architecture trained with Adam for ~1–2 h. Show compression after
  accuracy plus the text-bottleneck rebuild. Caveat on screen: one proposer, one task.
