# Educational Videos

Source code for animated, narrated explainer videos in the style of 3Blue1Brown, made with
[Manim Community](https://www.manim.community/) v0.21.

| Series | Videos | Length | About |
|---|---|---|---|
| [Foundations](foundations/) | 14 (F01–F14) | ~27 min | The math and code behind LLMs: vectors, dot products, matrices, nonlinearity, exp/log, probability, softmax, statistics, waves, gradients, NumPy, neural nets, autograd, train/validation data |
| [How LLMs Work](how-llms-work/) | 14 (1–14) | ~32 min | A large language model from scratch: tokens → embeddings → attention → transformer blocks → training → a real tiny GPT → chatbots |
| [LLMs in Practice](llms-in-practice/) | 12 (P01–P12) | ~30 min | Building with LLMs: prompts, context, sampling, embeddings, RAG, tool use, agents, LoRA, quantization, evaluation, safety. Every episode ships a study guide and runnable code |
| [Deep Dive](deep-dive/) | 45 (D01–D45) | ~113 min | Inside a modern LLM, piece by piece: BPE, RoPE, attention variants, normalization, training and scaling, MoE, inference tricks, RLHF/DPO, interpretability. Every episode ships a study guide and runnable code |
| [How AI Agents Work](agents/) | 14 (A01–A14) | ~33 min | Inside a coding-agent harness: the loop, tools, editing, commands, sandboxes and approvals, instructions, the context budget, MCP, sub-agents, evaluation. Real traces from Codex CLI and a local model |
| [How Generative Models Work](generative/) | 18 (G01–G18) | ~46 min | Models that make pictures and sound: autoencoders, VAEs, GANs, diffusion, flow matching, guidance, CLIP, latent diffusion, then spectrograms, audio codecs, text to speech and Whisper. Every model trains on a CPU |
| [Reinforcement Learning for LLMs](rl-llms/) | 14 (R01–R14) | ~32 min | RL the way language models use it, written from scratch: REINFORCE, baselines, the KL leash, PPO, GRPO, reward models and reward hacking, verifiable rewards, reasoning, agents and self-play |
| [The Frontier: Self-Improvement and Memory](frontier/) | 31 so far (X01–X31) | ~1 h | Current research, rebuilt at small scale: models that edit their own weights (weight-space programming, self-rewriting), agents that rewrite their own harness, and memory for agents, upgraded episode by episode |
| [Interpretability, Hands-On](interpretability/) | 14 (I01–I14) | ~28 min | Open a model and test every explanation: activations, probes and controls, the logit lens, patching, superposition, sparse autoencoders, steering, induction heads, a circuit for addition, fact editing, illusions, and a finale that scores our explanation (predict, control, compress) |
| [Evaluating LLMs, Hands-On](evals/) | 14 (E01–E14) | ~26 min | When is a benchmark number real? Error bars, prompt and format sensitivity, answer scoring, multiple choice, contamination, item difficulty, overfitting the benchmark, calibration, LLM judges and their biases, pass@k, agents, and a finale that checks a leaderboard |
| [Math for Machine Learning, Properly](math-ml/) | 16 (M01–M16) | ~32 min | The math of Foundations one level deeper, with every idea measured on a real model or a real training run, on a CPU |
| [Train Your Own LLM](train-llm/) | 14 (T01–T14) | ~26 min | One small language model built end to end on one CPU server: data, tokenizer, scaling law, a 25-hour training run, evaluation, instruction tuning, DPO, quantisation. [Download the finished model](https://github.com/luilan/educational-videos/releases/tag/train-llm-v1) |
| [Can AI Really…?](can-ai-really/) | 17 (C01–C17) | ~3 min each | For everyone, no technical background needed: one question per episode, both sides, our own tests and named studies, a verdict, and something to try yourself |
| [Trick the AI: Security for LLMs and Agents](trick-the-ai/) | 12 (S01–S12) | ~27 min | How AI assistants are attacked and how to defend them, tested only on our own toy assistants with made-up data: prompt injection, leaked secrets, poisoned memory, bad tools, guards, approvals, and a safe assistant at the end |
| [Classic Machine Learning, From Scratch](classic-ml/) | 14 (B01–B14) | ~31 min | Machine learning for tables, written in NumPy and tested on real public data: baselines, regression, trees, forests, boosting, k-means, a small neural network. Every method has to beat the simpler one before it |
| [Why? Cause and Effect, From Scratch](cause-effect/) | 14 (W01–W14) | ~32 min | Is it a cause, or only chance, a hidden third thing, or the way we looked? Toy worlds where we know the true answer, one trap per episode, and how to repair it |
| [Find It: Search and Recommendations, From Scratch](search/) | 10 of 14 (Q01–Q10) | ~23 min | How a search box finds the right page among millions: the index, which words count, typos, links, meaning, and recommendations, built step by step in plain Python |

Foundations is an optional pre-series: each video ends by pointing to the main episodes that use it.

Every episode has a study-guide PDF (`<series>/study/<id>_study.pdf`) and, from LLMs in Practice on, runnable code
(`<series>/code/<id>_<topic>/`).

## Study with StepStone (Android app)

[**StepStone**](https://luilan.github.io/educational-videos/stepstone/) is a free study companion for these lessons:
the same concepts, video frames and questions as the study guides, one concept at a time. Each concept unlocks when you
have answered the one before it, and what you miss comes back for review after 1, 3 and 7 days.

1. On an Android phone (8.0 or newer), open the
   [download page](https://luilan.github.io/educational-videos/stepstone/) and tap **Download for Android**
   (or get [StepStone.apk](https://github.com/luilan/educational-videos/releases/latest/download/StepStone.apk)
   directly). The app is not in the Play Store, so Android asks you to allow installing apps from your browser once.
2. Open StepStone and pick a series. Start with Foundations or How LLMs Work if you are new.
3. Nothing else to do: the app checks for new episodes and new versions of itself on its own. New lessons appear as
   soon as their video is published, and updated lessons get an *Updated* badge. Videos play from YouTube or can be
   downloaded for offline study.

Source: [stepstone/android](stepstone/android/) · content format: [stepstone/FORMAT.md](stepstone/FORMAT.md)

## Repository layout

```
framework/          shared code used by every video
  voiced_scene.py     VoicedScene: plays narration sections and cues animations to spoken words
  intro.py            the "token" title intro used at the start of every video
  common.py           shared visuals: token boxes, code panels, end cards
  voice.py            narration generator (Kokoro TTS + Whisper word timestamps)
  review_sheet.py     contact sheet of section-end frames, for QA
  review_mid.py       contact sheet of mid-section frames, for QA
  intro_styles.py     the five intro styles that were tried
  study_guide.py      builds a lesson's study-guide PDF from <series>/study/<id>_study.py
  download_models.sh  fetches the TTS model into tts/
foundations/        pre-series: fNN_script.py + fNN_scene.py per video (+ study/)
how-llms-work/      main series: vNN_script.py + vNN_scene.py per episode
  study/              one study-guide PDF per episode (+ its source and video frames)
  tiny_gpt/           the ~100-line GPT trained for episodes 11–12
render.sh           render one video
narrate.sh          (re)generate one video's narration
```

## How a video is made

1. **Script**: `<series>/<id>_script.py` holds the title, tagline and narration, one string per section.
2. **Narration**: `./narrate.sh <series> <id>` synthesizes each section with the Kokoro `af_heart` voice and
   transcribes it with faster-whisper to get a timestamp for every word. Output: `voice/<id>/s<N>.wav` plus `sections.json`.
3. **Scene**: `<series>/<id>_scene.py` subclasses `VoicedScene`. It calls `self.section(i)` to start section *i*'s audio,
   `self.at("word")` to wait until that word is spoken, and `self.end_section()` to wait for the section to finish.
   Rendering prints a warning if animations run longer than their narration.
4. **Render**: `./render.sh <series> <id>` (1080p60) or `./render.sh <series> <id> -ql` (fast 480p draft).

## Study guides

Every video has a study-guide PDF in `<series>/study/<id>_study.pdf` (28 guides, about 300 pages, 670 questions).
Each guide splits the lesson into concepts, to be mastered one at a time. Each concept has a short explanation,
a frame from the video with its timestamp, a key idea and a check of 3–4 questions (multiple choice, true/false,
calculations, ordering and hands-on code). Answers with explanations are at the end. Every numeric answer and code
output was checked by running it.

The content lives in `<series>/study/<id>_study.py`. To rebuild a PDF (needs Google Chrome or Chromium and `pypdf`;
frames are cached in `study/img/`, so the rendered video is only needed for new figures):

```bash
python framework/study_guide.py how-llms-work v05
```

## Setup

```bash
# System libraries for Manim (Ubuntu/Debian)
sudo apt-get install -y pkg-config libcairo2-dev libpango1.0-dev python3-dev

python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu   # CPU PyTorch (tiny GPT, F13)
pip install -r requirements.txt

framework/download_models.sh        # Kokoro TTS model, ~340 MB, into tts/ (git-ignored)
```

LaTeX is **not** required: all text and math on screen uses Manim's `Text` (no `MathTex`/`Tex`).
The first `./narrate.sh` run also downloads the Whisper `small.en` model.

```bash
./narrate.sh how-llms-work v01     # only needed once per video (audio is git-ignored)
./render.sh  how-llms-work v01     # → how-llms-work/media/videos/v01_scene/1080p60/WhatAnLLMDoes.mp4
```

## Notes

- Rendered videos (`media/`) and narration audio (`*.wav`) are not committed. `sections.json` is kept because the
  scenes' cue words depend on it. Kokoro output is deterministic, so regenerated audio matches it.
- Made-up example numbers are captioned "illustrative" on screen. Real figures (GPT-2 token IDs and sizes, the tiny
  GPT's parameters and losses) were checked against real tokenizers, code and training runs.
- Text-to-speech pronunciation fixes live in the scripts themselves (e.g. "byte pair, encoding", "Pre-fill").

## License

The code in this repository is under the [MIT License](LICENSE). The study guides (the PDFs, and their text and pictures in the `study/`
folders) are under [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/): you may share and change them,
also commercially, if you name mrluilan as the author, link to the license, and say what you changed.

Material from other people keeps its own license, which is named next to it: for example the Wikivoyage texts in
`can-ai-really/code/c13_fool` (CC BY-SA 3.0), the METR data in `can-ai-really/code/c09_agents` (CC BY 4.0), and the upstream code in
`frontier/code/x20_writing_the_weights` (MIT, see `LICENSE_upstream`).
