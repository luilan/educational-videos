# Train Your Own LLM, episode 2 · Getting the Data

What's inside TinyStories (Eldan & Li, 2023; V2, the stories written by GPT-4; licence CDLA-Sharing-1.0)? `data.py`
counts stories, words, lengths, vocabulary, openings and unusual characters.

```bash
mkdir -p /data/videos/datasets/tinystories && cd /data/videos/datasets/tinystories
curl -LO https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-train.txt
curl -LO https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-valid.txt
cd - && python data.py /data/videos/datasets/tinystories      # a few minutes; writes results.json
```

Results (17 Dec 2026, `run_2026-12-17.txt`):

- Training file 2,228 MB: 2,717,495 stories, 2,185M characters, 436.7M words. Validation (our test set, never
  trained on): 27,630 stories, 4.4M words.
- Story length: median 144 words; 5th–95th percentile 103–294; longest 963.
- 45,778 distinct lower-case words. The top 10 cover 27.8% of the text, the top 100 63.2%, the top 1,000 92.3%,
  the top 10,000 99.9%; 3,360 words cover 99%; 12,631 words appear exactly once.
- Most common words: the, and, a, to, was, they, he, it, she, said.
- Openings: "Once upon a time" starts 59.7% of stories, "One day a little" 9.3%, "One day a boy" 3.1%.
- Non-ASCII characters: 454,231 (0.021%), mostly curly quotes and dashes.
