"""Build the YouTube upload manifests (uploader/series.py format) for both series.

    python youtube/build_manifests.py

Writes youtube/foundations.json and youtube/how-llms-work.json: one playlist each, one entry per video with
title, description (summary, chapters, series links, credits, AI disclosure), Education category, public (user decision 2026-10-03).
Chapters come from each study guide's concept segments; YouTube ignores all chapters of a video unless the
first starts at 0:00 and every chapter lasts at least 10 seconds, so a too-short chapter absorbs the next one.
"""
import glob
import html
import importlib.util
import json
import os
import re

import av

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENDERS = "/home/codex/manim-video/llm_series/media/videos"
MIN_CHAPTER = 10
CATEGORY_EDUCATION = "27"
REPO = "https://github.com/luilan/educational-videos"
STEPSTONE = "https://luilan.github.io/educational-videos/stepstone/"
STEPSTONE_LINE = (f"Study it one concept at a time in StepStone, the free Android app for this channel's lessons; "
                  f"new episodes appear in the app by themselves: {STEPSTONE}")

CREDITS = ("Credits\n"
           "Animated with Manim Community Edition (https://www.manim.community), the community-maintained "
           "version of Manim, the math animation engine created by Grant Sanderson (3Blue1Brown).")
TINY_SHAKESPEARE = "Training text: Tiny Shakespeare, from Andrej Karpathy's char-rnn project."
AI_DISCLOSURE = ("Made with AI assistance\n"
                 "The script, animation code and examples in this video were created with the help of AI "
                 "(Claude, by Anthropic). The narration is an AI-generated voice (Kokoro text-to-speech).")

SERIES = {
    "foundations": {
        "prefix": "f", "label": "How LLMs Work: Foundations",
        "playlist": ("How LLMs Work: Foundations",
                     "Short videos on the math and code behind large language models: vectors, dot products, "
                     "matrices, nonlinearity, exponentials and logs, probability, softmax, statistics, waves, "
                     "gradients, NumPy, neural networks, autograd and train/validation data. Each video points "
                     "to the How LLMs Work episodes that use it."),
    },
    "how-llms-work": {
        "prefix": "v", "label": "How LLMs Work",
        "playlist": ("How LLMs Work",
                     "A large language model, built up from scratch: tokens, embeddings, position, attention, "
                     "the MLP, transformer blocks, probabilities, training, a real tiny GPT, and two bonus "
                     "episodes on the KV cache and on turning a GPT into a chatbot. New to the math? Start with "
                     "the How LLMs Work: Foundations playlist."),
    },
}


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(text):
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()
    return text.replace("<", "\u2039").replace(">", "\u203a")  # YouTube rejects < and > (e.g. <tool_call>)


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def chapters(concepts, duration):
    marks = [[c["segment"][0], c["title"]] for c in concepts]
    marks[0][0] = 0  # the ~8 s title intro joins the first concept
    merged = []
    for start, title in marks:
        if merged and start - merged[-1][0] < MIN_CHAPTER:
            merged[-1][1] += " · " + title  # previous chapter too short: it absorbs this one
        else:
            merged.append([start, title])
    while len(merged) > 1 and duration - merged[-1][0] < MIN_CHAPTER:
        last = merged.pop()
        merged[-1][1] += " · " + last[1]
    assert len(merged) >= 3 and merged[0][0] == 0
    return [f"{mmss(start)} {title}" for start, title in merged]


def foundations_index():
    """Main episode -> [(F number, title)] from the Foundations scripts' USED_IN."""
    uses = {}
    for n in range(1, 15):
        script = load(os.path.join(ROOT, "foundations", f"f{n:02d}_script.py"))
        for episode, _ in script.USED_IN:
            uses.setdefault(episode, []).append((n, script.TITLE))
    return uses


def build(series):
    cfg = SERIES[series]
    background = foundations_index() if series == "how-llms-work" else {}
    episodes = []
    for n in range(1, 15):
        vid = f"{cfg['prefix']}{n:02d}"
        script = load(os.path.join(ROOT, series, f"{vid}_script.py"))
        study = load(os.path.join(ROOT, series, "study", f"{vid}_study.py"))
        (video,) = glob.glob(os.path.join(RENDERS, f"{vid}_scene", "1080p60", "*.mp4"))
        with av.open(video) as container:
            duration = float(container.duration / av.time_base)

        if series == "how-llms-work":
            tag = f"Ep. {n}" + (" (bonus)" if n >= 13 else "")
            title = f"{script.TITLE} | How LLMs Work, {tag}"
            where = f"Episode {n} of the How LLMs Work series" + (" (bonus episode)." if n >= 13 else ".")
            refs = background.get(n)
            if refs:
                items = [f"F{f:02d} ({t})" for f, t in refs]
                listed = ", ".join(items[:-1]) + " and " + items[-1] if len(items) > 1 else items[0]
                where += " Background math in Foundations " + listed + "."
        else:
            title = f"{script.TITLE} | How LLMs Work: Foundations F{n:02d}"
            where = f"Foundations F{n:02d}" + (" (extra)" if n >= 12 else "") + ", a pre-series for How LLMs Work."
            if n == 11:
                where += " The code in episodes 3 to 13 uses these NumPy basics."
            else:
                eps = [str(e) for e, _ in script.USED_IN]
                where += " Used in episode" + ("s " if len(eps) > 1 else " ") + \
                    (", ".join(eps[:-1]) + " and " + eps[-1] if len(eps) > 1 else eps[0]) + "."

        summary = plain(study.LESSON["intro"])
        summary = re.sub(r"\b([Tt]his (bonus )?)lesson\b", r"\1video", summary)
        # Drop sentences that only make sense in the study guide (its exercises), not under a video.
        summary = " ".join(sentence for sentence in re.split(r"(?<=[.!?])\s+", summary)
                           if not re.search(r"questions ask you|your prediction", sentence))
        links = (f"Study guide for this lesson (PDF): {REPO}/blob/main/{series}/study/{vid}_study.pdf\n"
                 f"All lessons, study guides and source code: {REPO}\n"
                 f"{STEPSTONE_LINE}")
        parts = [script.TAGLINE.rstrip(".") + ".", links, summary, "Chapters\n" + "\n".join(chapters(study.CONCEPTS, duration)),
                 where, CREDITS]
        if vid in ("v11", "v12", "f14"):
            parts[-1] += "\n" + TINY_SHAKESPEARE
        parts.append(AI_DISCLOSURE)
        description = "\n\n".join(parts)
        assert "<" not in title + description and ">" not in title + description
        assert len(title) <= 100 and len(description.encode()) <= 5000, vid
        assert not re.search(r"\b(guide|lesson|Check \d|exercises?|questions ask)\b", summary), (vid, summary)
        episodes.append({"file": video, "title": title, "description": description,
                         "category_id": CATEGORY_EDUCATION, "privacy": "public",
                         "made_for_kids": False, "contains_synthetic_media": False})
    title, description = cfg["playlist"]
    description += f"\n\nStudy guides (PDF) and source code: {REPO}\n{STEPSTONE_LINE}"
    return {"playlist": {"title": title, "description": description, "privacy": "public"},
            "episodes": episodes}


# ---------------------------------------------------------------------------- batched series (released as ready)
BATCHED = {
    "llms-in-practice": {
        "prefix": "p", "label": "LLMs in Practice",
        "playlist": ("LLMs in Practice",
                     "How real products are built on top of a language model: prompts and context, context windows, "
                     "sampling, embeddings and search, RAG, tool use, agents, fine-tuning and LoRA, quantization, "
                     "evaluation and safety. Every episode has a study guide (PDF) and runnable code. "
                     "Follows the How LLMs Work series."),
        "where": "Episode {n} of LLMs in Practice, the follow-on to How LLMs Work. "
                 "New to transformers? Start with the How LLMs Work playlist.",
    },
    "deep-dive": {
        "prefix": "d", "label": "How LLMs Work: Deep Dive",
        "playlist": ("How LLMs Work: Deep Dive",
                     "Inside a modern LLM, piece by piece: tokenization, position, attention, normalization, training "
                     "and scaling, mixture of experts, inference tricks, post-training and interpretability. Every "
                     "episode is built on real code you can run, with a study guide (PDF). Start with How LLMs Work."),
        "where": "Episode {n} of How LLMs Work: Deep Dive. Prerequisite: the How LLMs Work playlist.",
    },
    "agents": {
        "prefix": "a", "label": "How AI Agents Work",
        "playlist": ("How AI Agents Work: Inside the Harness",
                     "How coding agents really run: the agent loop, tool calling, reading and editing code, running "
                     "commands, sandboxes and approvals, instructions and AGENTS.md, the context budget, MCP, sub-agents "
                     "and evaluation. Built from the open-source Codex CLI and a tiny harness we write step by step, with "
                     "real traces from a local model. Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of How AI Agents Work: Inside the Harness. Background: the LLMs in Practice playlist.",
    },
    "generative": {
        "prefix": "g", "label": "How Generative Models Work",
        "playlist": ("How Generative Models Work: Images and Sound",
                     "How models make pictures and voices: autoencoders, VAEs and GANs, diffusion and flow matching, "
                     "U-Nets, conditioning and classifier-free guidance, CLIP, latent diffusion and diffusion "
                     "transformers, then sound: spectrograms, neural audio codecs, text to speech and Whisper. Every "
                     "model is small enough to train on a laptop CPU. Every episode has a study guide (PDF) and "
                     "runnable code."),
        "where": "Episode {n} of How Generative Models Work. Background: the Foundations and How LLMs Work playlists.",
    },
    "rl-llms": {
        "prefix": "r", "label": "Reinforcement Learning for LLMs",
        "playlist": ("Reinforcement Learning for LLMs",
                     "Reinforcement learning the way language models use it, built from scratch and measured: learning "
                     "from a grade, REINFORCE, baselines, the KL leash, PPO and GRPO, reward models and reward hacking, "
                     "verifiable rewards, learning to reason, RL for agents and self-play. Every algorithm trains on a "
                     "CPU. Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Reinforcement Learning for LLMs. Background: the How LLMs Work playlist; "
                 "the Deep Dive post-training episodes are optional.",
    },
    "frontier": {
        "prefix": "x", "label": "The Frontier",
        "playlist": ("The Frontier: Self-Improvement and Memory",
                     "Current AI research, rebuilt at a size you can run: models that edit their own weights "
                     "(weight-space programming and self-rewriting), agents that rewrite their own harness, and "
                     "memory for agents, upgraded episode by episode and scored on one benchmark. Every paper is "
                     "named and dated, and single preprints are labelled as such. Every episode has a study guide "
                     "(PDF) and runnable code."),
        "where": "Episode {n} of The Frontier: Self-Improvement and Memory. Background: the How LLMs Work and "
                 "How AI Agents Work playlists.",
    },    "interpretability": {
        "prefix": "i", "label": "Interpretability, Hands-On",
        "playlist": ("Interpretability, Hands-On",
                     "Open a model and test every explanation: recording activations, linear probes and their "
                     "controls, the logit lens, activation and attribution patching, superposition, sparse "
                     "autoencoders and automatic feature labels, steering, induction heads, a circuit for addition, "
                     "fact editing and interpretability illusions. On a tiny adder and Qwen2.5-0.5B, all on a CPU. "
                     "Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Interpretability, Hands-On. Background: the How LLMs Work playlist and the "
                 "Deep Dive interpretability episodes.",
    },
    "evals": {
        "prefix": "e", "label": "Evaluating LLMs, Hands-On",
        "playlist": ("Evaluating LLMs, Hands-On",
                     "When is a benchmark number real? Build evaluations from scratch and attack them: error bars, "
                     "prompt and format sensitivity, answer scoring, multiple choice, contamination, item difficulty, "
                     "overfitting the benchmark, calibration, LLM judges and their biases, pass@k and agents. On "
                     "Qwen models and benchmarks we write ourselves, all on a CPU. Every episode has a study guide "
                     "(PDF) and runnable code."),
        "where": "Episode {n} of Evaluating LLMs, Hands-On. Background: the How LLMs Work playlist.",
    },
    "math-ml": {
        "prefix": "m", "label": "Math for Machine Learning, Properly",
        "playlist": ("Math for Machine Learning, Properly",
                     "The math behind language models, one level deeper than Foundations: bases and rank, matrices as "
                     "maps, eigenvectors, the SVD and PCA, Jacobians, gradient descent, Adam, curvature, expectation and "
                     "variance, maximum likelihood, Bayes, high dimensions, entropy and KL divergence. Every idea is "
                     "measured on a real model you can run on a CPU. Every episode has a study guide (PDF) and "
                     "runnable code."),
        "where": "Episode {n} of Math for Machine Learning, Properly. Background: the How LLMs Work: Foundations playlist.",
    },
    "train-llm": {
        "prefix": "t", "label": "Train Your Own LLM",
        "playlist": ("Train Your Own LLM",
                     "One project, start to finish: we train our own small language model on a single CPU server. Get "
                     "and clean the data, train a tokenizer, size the model to the budget, pretrain it, debug and scale "
                     "the training, evaluate it honestly, then fine-tune it into a chatbot and ship it. Every episode "
                     "has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Train Your Own LLM. Background: the How LLMs Work playlist.",
    },
    "can-ai-really": {
        "prefix": "c", "label": "Can AI Really…?",
        "playlist": ("Can AI Really…?",
                     "Your opinion, built on facts. Can AI really think, understand, reason, be creative, take your job? "
                     "Each episode takes one question, gives the strongest case on both sides, shows the evidence (our own "
                     "tests and published studies, named and dated) and ends with a plain verdict and something to try "
                     "yourself. No technical background needed. Every episode has a study guide (PDF) with its sources."),
        "where": "Episode {n} of Can AI Really…? No background needed.",
    },
    "trick-the-ai": {
        "prefix": "s", "label": "Trick the AI",
        "playlist": ("Trick the AI: Security for LLMs and Agents",
                     "How do AI assistants get fooled, and how do you protect them? We build small assistants, attack them "
                     "ourselves, and measure which defences work and what they cost: prompt injection, hidden orders, leaked "
                     "secrets, poisoned memory, unsafe tools, guards and approvals. All attacks run only against our own toy "
                     "systems. Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Trick the AI. Background: the LLMs in Practice playlist helps, but isn't needed.",
    },
    "classic-ml": {
        "prefix": "b", "label": "Classic Machine Learning",
        "playlist": ("Classic Machine Learning, From Scratch",
                     "Machine learning for tables, built from scratch with NumPy and tested on real public data: baselines, linear "
                     "and logistic regression, nearest neighbours, decision trees, random forests, boosting and k-means. Every "
                     "method has to beat the simpler one before it. Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Classic Machine Learning, From Scratch. Background: the Foundations playlist helps, but isn't needed.",
    },
    "cause-effect": {
        "prefix": "w", "label": "Why? Cause and Effect",
        "playlist": ("Why? Cause and Effect, From Scratch",
                     "Is it a cause, or only chance, a hidden third thing, or the way we looked? Each episode builds a small world where "
                     "we know the true answer, runs into one trap, measures how wrong the result is, and repairs it. Every episode has a "
                     "study guide (PDF) and runnable code."),
        "where": "Episode {n} of Why? Cause and Effect, From Scratch. No background needed.",
    },
    "search": {
        "prefix": "q", "label": "Find It: Search and Recommendations",
        "playlist": ("Find It: Search and Recommendations, From Scratch",
                     "How does a search box find the right page among millions, in a moment? This series builds a search engine step by "
                     "step: the index, which words count, typos, links, meaning, and at the end recommendations. Every step has to beat "
                     "the one before it. Every episode has a study guide (PDF) and runnable code."),
        "where": "Episode {n} of Find It: Search and Recommendations, From Scratch. No background needed.",
    },
}
PRACTICE = "llms-in-practice"


def batched_files(series, n):
    """Paths of everything episode n needs before release, or None if any is missing."""
    vid = f"{BATCHED[series]['prefix']}{n:02d}"
    base = os.path.join(ROOT, series)
    code = glob.glob(os.path.join(base, "code", f"{vid}_*"))
    video = glob.glob(os.path.join(base, "media", "videos", f"{vid}_scene", "1080p60", "*.mp4"))
    files = {"script": os.path.join(base, f"{vid}_script.py"), "scene": os.path.join(base, f"{vid}_scene.py"),
             "study": os.path.join(base, "study", f"{vid}_study.py"),
             "pdf": os.path.join(base, "study", f"{vid}_study.pdf")}
    if len(code) != 1 or len(video) != 1 or not all(os.path.exists(f) for f in files.values()):
        return None
    return dict(files, code=code[0], video=video[0])


def build_batch(series, numbers, playlist_id=None):
    """Manifest for the given episode numbers of a batched series; reuse playlist_id once the playlist exists."""
    cfg = BATCHED[series]
    episodes = []
    for n in numbers:
        f = batched_files(series, n)
        assert f, f"{series} episode {n} is not complete"
        vid = f"{cfg['prefix']}{n:02d}"
        script, study = load(f["script"]), load(f["study"])
        with av.open(f["video"]) as container:
            duration = float(container.duration / av.time_base)
        code_url = f"{REPO}/tree/main/{series}/code/{os.path.basename(f['code'])}"
        links = (f"Study guide for this lesson (PDF): {REPO}/blob/main/{series}/study/{vid}_study.pdf\n"
                 f"Code for this episode: {code_url}\n"
                 f"All lessons, study guides and source code: {REPO}\n"
                 f"{STEPSTONE_LINE}")
        summary = plain(study.LESSON["intro"])
        summary = re.sub(r"\b([Tt]his (bonus )?)lesson\b", r"\1video", summary)
        parts = [script.TAGLINE.rstrip(".") + ".", links, summary,
                 "Chapters\n" + "\n".join(chapters(study.CONCEPTS, duration)), cfg["where"].format(n=n), CREDITS]
        if os.path.exists(os.path.join(ROOT, "how-llms-work", "tiny_gpt", "input.txt")) and \
                "Shakespeare" in open(f["script"]).read():
            parts[-1] += "\n" + TINY_SHAKESPEARE
        parts.append(AI_DISCLOSURE)
        description = "\n\n".join(parts)
        title = f"{script.TITLE} | {cfg['label']}, Ep. {n}"
        assert "<" not in title + description and ">" not in title + description, vid
        assert len(title) <= 100 and len(description.encode()) <= 5000, vid
        episodes.append({"file": f["video"], "title": title, "description": description,
                         "category_id": CATEGORY_EDUCATION, "privacy": "public",
                         "made_for_kids": False, "contains_synthetic_media": False})
    if playlist_id:
        playlist = {"id": playlist_id}
    else:
        title, description = cfg["playlist"]
        playlist = {"title": title, "description": description + f"\n\nStudy guides (PDF) and source code: {REPO}\n{STEPSTONE_LINE}",
                    "privacy": "public"}
    return {"playlist": playlist, "episodes": episodes}


def practice_files(n):                       # kept for older callers
    return batched_files(PRACTICE, n)


def build_practice(numbers, playlist_id=None):
    return build_batch(PRACTICE, numbers, playlist_id)


if __name__ == "__main__":
    for series in SERIES:  # Foundations first: the main episodes point back to it
        path = os.path.join(ROOT, "youtube", f"{series}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(build(series), f, indent=2, ensure_ascii=False)
            f.write("\n")
        print("wrote", os.path.relpath(path, ROOT))
