"""Study guide content for Train Your Own LLM, episode 11: What It Learned, and What It Didn't.

Build:  python framework/study_guide.py train-llm t11
Every number comes from code/t11_what_it_learned (learned.json, learned_t06model.json, copies.json).
"""

LESSON = {
    "series": "Train Your Own LLM",
    "label": "Episode 11",
    "title": "What It Learned, and What It Didn't",
    "tagline": "Consistency, copying, and the limits of a small model",
    "duration": "2:03",
    "intro": """<p>The one-day model keeps its characters straight: it reuses the character's name in 99% of continuations
(the 44-minute model: 85%) and gets about 96% of he/she words right. Its logic is weaker. Is it copying? 21% of the
13-token windows in its samples occur in the training data, against 15% for stories it never saw and 14% for the
episode 6 model: longer training made it repeat more, but what it repeats is the most generic phrasing.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 9 and 10; the Evals series discusses
contamination and n-gram overlap. Code: <code>code/t11_what_it_learned</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Consistency, and where it stops",
        "segment": (7.7, 52.8),
        "figures": [{"t": 29.5, "caption": "The character's name is used again in 99% of continuations (episode 6 "
                                           "model: 85%)."},
                    {"t": 39.5, "caption": "96% of he/she words match the character (a rough, conservative count)."},
                    {"t": 52.0, "caption": "Fluent, consistent, and illogical: Lily opens a box and finds all her "
                                           "friends."}],
        "body": [
            """<p>200 prompts introduce a named girl or boy (“Once upon a time, there was a girl named Lily.”) and the
model writes 120 more tokens. The one-day model uses the name again in 99% of them; the 44-minute model of episode 6 in
85%. Of the she/her and he/him/his words, 95.9% match the character's gender (episode 6: 92.6%). The count is
conservative: a mother in a boy's story is counted as a mistake.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Tracking a name over a few sentences is a pattern; understanding what happens is not. In one sample
Lily opens her box of toys and “found all her friends. They were so happy.” Grammar and names are learned well;
physical and causal common sense much less, which is expected for 22 million parameters trained on children's
stories.</p>""",
            '{fig2}',
            """<div class="box key"><b class="t">Key idea</b>Test specific abilities with targeted prompts, and read the
samples: averages hide what kind of mistakes a model makes.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In how many of the 200 continuations did the episode 6 model fail to use the name "
                                    "again (85%)?",
             "answer": "30.", "why": "200 × 0.15 = 30.",
             "key": {"parts": [{"label": None, "value": 30, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“A 96% pronoun-match score means the model gets 4% of characters' genders wrong.”",
             "answer": "False.", "why": "The count includes other characters' pronouns (a mother's “she” in a boy's "
                                       "story), so real mistakes are fewer.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Measuring copying with a baseline",
        "segment": (52.8, 87.6),
        "figures": [{"t": 64.5, "caption": "Every 13-token window of a sample, looked up among 546,039,024 training "
                                           "windows."},
                    {"t": 87.0, "caption": "Windows found in training: test stories 15%, one-day model 21%, episode 6 "
                                           "model 14%."}],
        "body": [
            """<p>To see whether a model copies, cut each sample into overlapping windows of 13 tokens and check each
against every window of the training data. We hash each window to one 64-bit number, sort all 546 million training
hashes once (4.4 GB), and look each sample window up with a binary search.</p>""",
            '{fig0}',
            """<p>A raw share means nothing without a baseline: simple stories reuse the same phrases. Test stories that
no model trained on, written independently, already have 15.0% of their windows in the training data. The one-day
model's samples have 21.1%, the episode 6 model's 13.6%. So the longer-trained model repeats training text noticeably
more than independent writers do; the short-trained one does not.</p>""",
            '{fig1}',
            """<div class="box key"><b class="t">Key idea</b>Memorisation grows with training on the same data; measure it
against a baseline of unseen text.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many 13-token windows does a 150-token sample have?",
             "answer": "138.", "why": "150 − 13 + 1 = 138.",
             "key": {"parts": [{"label": None, "value": 138, "tol": 0, "unit": None}]}},
            {"kind": "number", "q": "About how many comparisons does a binary search need among 546 million sorted "
                                    "hashes? (nearest whole number)",
             "answer": "29.", "why": "log₂(546 × 10⁶) = 29.0.",
             "key": {"parts": [{"label": None, "value": 29, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "What gets memorised",
        "segment": (87.6, 115.2),
        "figures": [{"t": 100.5, "caption": "The longest copied stretch, 58 tokens: the most generic story opening "
                                            "there is."},
                    {"t": 108.5, "caption": "Mostly recombination; memorisation of the commonest phrases."},
                    {"t": 114.5, "caption": "Hash, sort once, binary search."}],
        "body": [
            """<p>The longest stretch of a sample whose every 13-token window occurs in training is 58 tokens (mean over
samples 25; for the test stories 21, maximum 54). It is “there was a happy little girl named Lily. She loved to play
with her toys and have fun. One day, she found a big box in her room…”: not a particular story, but the phrasing
thousands of stories share. Note that a run of matching windows need not come from one training passage.</p>""",
            '{fig0}',
            """<p>So the model mostly recombines familiar phrases, and has memorised the commonest ones. There are no
secrets in TinyStories to leak, but in a model trained on private or copyrighted text, the same test is how
regurgitation is found.</p>""",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>What a model memorises first is what its data repeats
most.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If every 13-token window of a 58-token stretch occurs in the training data, that whole "
                                "stretch occurs there word for word.”",
             "answer": "False.", "why": "Consecutive windows can come from different training stories that share "
                                       "overlapping phrases.",
             "key": {"value": False}},
            {"kind": "code", "q": "<b>Try it yourself.</b> Check which windows of a sample occur in training.",
             "code": """def windows(ids):                 # one 64-bit hash per 13-token window
    h = 0
    for k in range(13):
        h = h * P + ids[k:k + n]
    return h
IDX = np.sort(windows(train))
pos = np.searchsorted(IDX, windows(sample))
found = IDX[pos] == windows(sample)""",
             "answer": "learned.py: 21.1% of sample windows found (test stories 15.0%).",
             "why": "Clip pos to len(IDX) − 1 before indexing; searchsorted can return len(IDX)."},
        ],
    },
]
