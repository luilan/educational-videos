# Evaluating LLMs, Hands-On

The tenth series. LLMs in Practice and Deep Dive each gave evaluation one overview episode. This series is the
hands-on version, in the style of Interpretability, Hands-On: every evaluation practice is built from scratch, run on
real models, and attacked with the experiment that shows when the number lies. Same format as the other series:
~2 minute narrated Manim episodes, a study-guide PDF, and runnable code for every number on screen. Ids `eNN`, code in
`code/eNN_<topic>/`.

Everything runs on our CPU-only server (16 threads, 62 GB, no GPU). Models:

- **Qwen2.5-0.5B-Instruct** and its base model (local), the models under test (Qwen3-4B turned out too slow on this CPU).
- **Claude** (through the claude CLI, costs reported) as a judge, never as the model under test.
- Benchmarks we write ourselves (arithmetic word problems, multiple choice on our own episode texts, small Python
  functions with unit tests), so that we know every answer and can be sure no model saw them in training.

The running question: **when is a benchmark number real?** Every episode shows one way the number can mislead, and the
check that catches it.

Prerequisites: How LLMs Work; LLMs in Practice's evaluation episode is optional. Foundations for statistics.

## Part 1 · One number
| Id | Title | Idea | Experiment |
|---|---|---|---|
| e01 | What Is an Eval? | A benchmark score = questions + prompt + decoding + answer extraction + scoring. Each choice changes the number | Build a 200-question arithmetic word-problem benchmark; score Qwen 0.5B; the same model gets very different scores under reasonable choices |
| e02 | Error Bars | A score on n questions is an estimate: the bootstrap, the standard error, how many questions you need; paired comparisons of two models | Bootstrap intervals for e01; two prompts 3 points apart: is it real? Paired vs unpaired tests; questions needed for ±1 point |
| e03 | The Prompt Changes the Score | Format sensitivity: few-shot count, instructions, option order, answer format (Sclar et al. 2023) | One model, 12 reasonable prompt formats, one benchmark: the spread; rankings of two models flip between formats |
| e04 | Scoring the Answer | Exact match, normalised match, regex extraction, a model grader: they disagree, and each fails differently | Score the same 600 answers four ways; read every disagreement; false negatives and false positives of each |
| e05 | Multiple Choice Two Ways | Score by the letter, or by the probability of each option; length normalisation (the lm-eval-harness choices); position bias | Capitals (easy) and arithmetic (hard) multiple choice in all four option orders: per-token normalisation favours long names; the letter score is a favourite letter; option probability copies numbers from the question |

## Part 2 · When the number lies
| Id | Title | Idea | Experiment |
|---|---|---|---|
| e06 | Contamination | Test questions in the training data inflate scores; detecting it from the model's probabilities (Min-K% Prob, Shi et al. 2023) | Fine-tune Qwen on half the test questions: +16 points; renamed questions keep it, new numbers remove most; familiarity AUC 0.85 |
| e07 | Easy, Hard, and Useless Questions | Item difficulty and discrimination: which questions separate models (item response theory, lite) | Score many model × prompt configurations; find questions everyone gets right or wrong; a smaller benchmark that ranks the same |
| e08 | Overfitting the Benchmark | Choosing prompts, checkpoints or seeds by the test score inflates it (adaptive overfitting) | Pick the best of 50 prompts on the test set; re-measure on fresh questions; the drop |
| e09 | Calibration | Does the model's confidence match its accuracy? Reliability diagrams, ECE; token probability vs stated confidence | Qwen on our benchmark: calibration of answer probabilities and of verbal confidence |

## Part 3 · Judges, samples and agents
| Id | Title | Idea | Experiment |
|---|---|---|---|
| e10 | A Model as the Judge | Grading open answers with an LLM (Zheng et al. 2023); agreement with known answers | Claude grades Qwen's free-form answers where the truth is known; agreement, and where it fails |
| e11 | Judge Biases | Position bias, verbosity bias, self-preference; swapping order as a fix | Pairwise judgments with order swapped; padded answers; the share of verdicts that flip |
| e12 | Pass@k | Sampling k times: the unbiased pass@k estimator (Chen et al. 2021); temperature trade-offs | Qwen writes 30 small Python functions checked by unit tests in a sandbox; pass@k by temperature; the naive estimator; one-draw spread |
| e13 | Evaluating Agents | Multi-step tasks: success varies run to run; pass^k (all of k runs); cost | Our own minimal harness (read/write/test/finish) on 10 bug-fix tasks, 8 runs each with Claude Haiku and Sonnet: per-task variance, pass^k vs pass@k, cost per success |
| e14 | Can We Trust the Leaderboard? | Put it all together (series finale) | Five systems (instruct, base, step by step, a prompt tuned on the test, a model fine-tuned on the test) on test and fresh questions with intervals and format spread: which ranks survive |

## Status
Complete (2026-12-03): 14 episodes, ~26 minutes.

## Production notes
- Release order is strict (e01 first). Every episode states its check on screen.
- Paper claims carry the paper's name and date; numbers on screen come from our runs.
- Claude judge calls: report the cost in the README; never more than a few dollars per episode.
- Kokoro pronunciation: "Kwen".
