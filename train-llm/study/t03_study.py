"""Study guide content for Train Your Own LLM, episode 3: Cleaning and Deduplication.

Build:  python framework/study_guide.py train-llm t03
Every number comes from code/t03_cleaning (scan.json, flags_check.json, memo.json) or from the arithmetic shown.
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 3",
    "title": "Cleaning and Deduplication",
    "tagline": "Does cleaning the data make a better model?",
    "duration": "2:26",
    "intro": """<p>Real training data needs cleaning: duplicates, broken text, test questions leaking in. We checked
TinyStories with hashes, MinHash and quality filters: it has one duplicate and 0.6% questionable stories. Then we
trained the same small model on the stories as they are, cleaned, and deliberately duplicated. The differences were
smaller than the effect of changing the random seed, except for extreme duplication. Lesson: measure noise before
believing a difference.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1–2. Code: <code>code/t03_cleaning</code>
(Python, NumPy, PyTorch; about 2 hours in total on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Finding duplicates",
        "segment": (7.7, 38.7),
        "figures": [{"t": 18.5, "caption": "What cleaning usually fights."},
                    {"t": 38.0, "caption": "2.7M stories: 1 copy, 1 near copy among 12,126 MinHash candidates, 0 test "
                                           "overlaps."}],
        "body": [
            """<p><b>Exact duplicates</b> are found by hashing each document, ideally after normalising it (lower-case,
letters and digits only) so trivial differences don't hide a copy. <b>Near duplicates</b> (the same text with small
edits) need <b>MinHash</b>: split each document into overlapping 5-word shingles, keep the minimum of 64 random hash
functions over them, and compare signatures; documents whose signatures match in some band are candidates, then
confirmed by Jaccard similarity (shared shingles / all shingles) ≥ 0.8. It scales to millions of documents without
comparing every pair.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>On all 2,717,495 TinyStories: 1 exact or normalised duplicate, 12,126 MinHash candidate pairs of which 1
is a real near copy, and no story shared with the test set (which would inflate test scores). The dataset was already
deduplicated by its authors.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Hash normalised text for copies, MinHash for near copies,
and always check overlap with the test set.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Two documents share 40 shingles and have 50 distinct shingles in total. What is "
                                    "their Jaccard similarity?",
             "answer": "0.8.", "why": "|A ∩ B| / |A ∪ B| = 40 / 50.",
             "key": {"parts": [{"label": None, "value": 0.8, "tol": 0.001, "unit": None}]}},
            {"kind": "short", "q": "Why is overlap between training and test data a problem?",
             "answer": "The model may have seen the test items during training, so the test score overstates how well "
                       "it handles new text.", "why": "Contamination."},
        ],
    },
    {
        "title": "Quality filters, and their mistakes",
        "segment": (38.7, 57.8),
        "figures": [{"t": 57.0, "caption": "Flags: 9,250 cut off, 5,359 repeating, 339 odd characters, 58 very short; "
                                           "1,212 'unfinished' just end with “The End”."}],
        "body": [
            """<p>Simple rules flagged 15,937 stories (0.59%): 10,463 not ending with a sentence-final mark, 5,359 that
repeat one sentence three or more times, 339 with unusual characters, 58 under 40 words. Checking the rule: 1,212 of
the "unfinished" stories end with "The End" and no full stop. They are complete, so the rule has false positives. Every
filter removes some good data along with the bad.</p>""",
            '{fig0}',
            """<div class="box key"><b class="t">Key idea</b>Inspect what a filter removes before trusting it.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "What share of the 'unfinished' flags were false positives (“The End”), in percent? "
                                    "(one decimal)",
             "answer": "About 11.6%.", "why": "1,212 / 10,462 (flags_check.py counts 10,462).",
             "key": {"parts": [{"label": None, "value": 11.6, "tol": 0.1, "unit": "%"}]}},
        ],
    },
    {
        "title": "Does it change the model? Measure the noise first",
        "segment": (57.8, 115.0),
        "figures": [{"t": 81.5, "caption": "Seed 0: as they are 0.853, cleaned 0.859, dirty 0.847."},
                    {"t": 97.5, "caption": "Seed 1 reorders them; the seed alone moved the loss by 0.013."},
                    {"t": 114.5, "caption": "Heavy duplication (100 stories ×900): 0.877, worse than every run without "
                                            "duplication."}],
        "body": [
            """<p>Same model (a byte-level model of about a million parameters), same budget (28.7M bytes), same 300,000
stories in three versions: as they are, cleaned (−0.59%), and dirty (30% of the stories replaced by copies of 1,000
favourites, each about 90 times). Test loss per byte with seed 0: 0.853, 0.859 and 0.847.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Training the same data with another random seed moved the loss by 0.013, more than any of those
differences; with seed 1 the order changes (cleaned 0.850 best, raw 0.867). So neither cleaning nor mild duplication
has a measurable effect here: each test-loss number has a ±0.008 interval from the test windows alone, and the seed adds
more. Extreme duplication (100 stories, about 900 copies each) gave 0.877, worse than all four runs without
duplication: about 30% of the budget was spent rereading the same text (one seed only).</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Before calling a difference real, train with two or more
seeds and compare with that spread.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Raw data gave 0.853 and 0.867 with two seeds. What is the difference? (three "
                                    "decimals)",
             "answer": "0.014.", "why": "0.867 − 0.853 (memo.py's paired estimate, on unrounded per-window losses: "
                                       "0.0134).",
             "key": {"parts": [{"label": None, "value": 0.014, "tol": 0.001, "unit": None}]}},
            {"kind": "tf", "q": "“Cleaned data gave a lower loss than raw data with both seeds.”",
             "answer": "False.", "why": "0.859 vs 0.853 (worse) with seed 0; 0.850 vs 0.867 (better) with seed 1.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Memorisation and the code",
        "segment": (115.0, 145.9),
        "figures": [{"t": 128.0, "caption": "Given 100 characters, the models match only about 3 more, even for stories "
                                            "seen ~900 times."},
                    {"t": 137.5, "caption": "Hashes, MinHash, and two seeds."}],
        "body": [
            """<p>Did any model learn the duplicated stories by heart? Given a story's first 100 characters, greedy
continuations matched the real text for only 3.1–4.1 characters on average, the same for stories seen about 900 times
as for ordinary ones; none of 300 stories was recited. A model this small cannot memorise much; larger models do, which
is a main reason to deduplicate. Episode 11 tests our big model.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Find exact duplicates after normalising.",
             "code": """seen = {}
for i, story in enumerate(stories):
    key = hash(re.sub(r"[^a-z0-9]+", " ", story.lower()))
    if key in seen:
        print("copy of", seen[key], ":", i)
    seen.setdefault(key, i)""",
             "answer": "On TinyStories: one copy among 2,717,495 stories.",
             "why": "Normalising makes copies with different punctuation or case collide."},
        ],
    },
]
