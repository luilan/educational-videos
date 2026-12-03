# Evaluating LLMs, Hands-On

The tenth series. LLMs in Practice and Deep Dive each gave evaluation one overview episode. This series is the
hands-on version, in the style of Interpretability, Hands-On: every evaluation practice is built from scratch, run on
real models, and attacked with the experiment that shows when the number lies. Same format as the other series:
~2 minute narrated Manim episodes, a study-guide PDF, and runnable code for every number on screen. Ids `eNN`, code in
`code/eNN_<topic>/`.

Everything runs on our CPU-only server (16 threads, 62 GB, no GPU). Models:

- **Qwen2.5-0.5B-Instruct** and **Qwen3-4B** (local), the models under test; the 4B model only where its CPU time is
  affordable.
- **tiny_gpt** trained from scratch where we need to control the training data (contamination).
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
| e05 | Multiple Choice Two Ways | Score by the probability of each option or by the generated letter; length normalisation (the lm-eval-harness choices) | A multiple-choice benchmark on our own texts: log-probability vs generation, with and without length normalisation; position bias |

## Part 2 · When the number lies
| Id | Title | Idea | Experiment |
|---|---|---|---|
| e06 | Contamination | Test questions in the training data inflate scores; detecting it from the model's probabilities (Min-K% Prob, Shi et al. 2023) | Train tiny_gpt with some test items leaked; the inflated score; paraphrased items expose it; Min-K% detection |
| e07 | Easy, Hard, and Useless Questions | Item difficulty and discrimination: which questions separate models (item response theory, lite) | Score many model × prompt configurations; find questions everyone gets right or wrong; a smaller benchmark that ranks the same |
| e08 | Overfitting the Benchmark | Choosing prompts, checkpoints or seeds by the test score inflates it (adaptive overfitting) | Pick the best of 50 prompts on the test set; re-measure on fresh questions; the drop |
| e09 | Calibration | Does the model's confidence match its accuracy? Reliability diagrams, ECE; token probability vs stated confidence | Qwen on our benchmark: calibration of answer probabilities and of verbal confidence |

## Part 3 · Judges, samples and agents
| Id | Title | Idea | Experiment |
|---|---|---|---|
| e10 | A Model as the Judge | Grading open answers with an LLM (Zheng et al. 2023); agreement with known answers | Claude grades Qwen's free-form answers where the truth is known; agreement, and where it fails |
| e11 | Judge Biases | Position bias, verbosity bias, self-preference; swapping order as a fix | Pairwise judgments with order swapped; padded answers; the share of verdicts that flip |
| e12 | Pass@k | Sampling k times: the unbiased pass@k estimator (Chen et al. 2021); temperature trade-offs | Qwen writes small Python functions checked by unit tests; pass@1 vs pass@10 by temperature; the biased naive estimator |
| e13 | Evaluating Agents | Multi-step tasks: success varies run to run; outcome vs trajectory; cost | A small agent task suite run 10 times each: per-task variance, pass^k (all of k runs), cost per success |
| e14 | Can We Trust the Leaderboard? | Put it all together: a leaderboard of our configurations with error bars, format spread and contamination checks (series finale) | Which differences survive every check |

## Production notes
- Release order is strict (e01 first). Every episode states its check on screen.
- Paper claims carry the paper's name and date; numbers on screen come from our runs.
- Claude judge calls: report the cost in the README; never more than a few dollars per episode.
- Kokoro pronunciation: "Kwen".
