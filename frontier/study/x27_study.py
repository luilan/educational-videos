"""Study guide content for The Frontier, episode 27: Best Today, Best Tomorrow?

Build:  python framework/study_guide.py frontier x27
Paper numbers: arXiv 2612.30693 (18 Dec 2026), main results. Our numbers: code/x27_future_score (23 Dec 2026).
"""

LESSON = {
    "series": "The Frontier: Self-Improvement and Memory",
    "label": "Episode 27",
    "title": "Best Today, Best Tomorrow?",
    "tagline": "Which version should an AI keep?",
    "duration": "2:18",
    "intro": """<p>An AI that trains on its own correct answers makes its own lessons. So the version with the best score today may not be the
one that learns the most. A paper from December 2026 shows this, and proposes a way to look ahead. In our tiny test, the order didn't turn
around: today's score was a good guide. But we saw two traps: a version that rose by giving up its method, and a trial that made all versions
alike.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> it helps to know that a model can be trained on its own checked answers.
Code and all results: <code>code/x27_future_score</code>.</div>""",
}

CONCEPTS = [
    {
        "title": "Why today's score can mislead",
        "segment": (7.5, 45.3),
        "figures": [{"t": 27.8, "caption": "Each version makes the lessons it learns from."},
                    {"t": 44.9, "caption": "The paper's method, and its gain over normal self-training."}],
        "body": [
            """<p><b>The loop.</b> A model writes answers, a checker keeps the correct ones, and the model trains on them. Then it starts again. In
this loop we can choose between several versions of the model, trained in slightly different ways. The usual choice is the one with the best
score now.</p>""",
            """<p><b>The warning.</b> Chen, Che, Wu and Du (PRELUDE, arXiv 2612.30693, 18 December 2026, a preprint) point out that each version
then learns from its own answers. Two versions can have the same score, but different kinds of correct answers, and so learn different things. The
authors prove that the order can turn around even if every single lesson is correct.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Their method.</b> PRELUDE lets one version go on, and uses a few small probes to predict how much each of the others would still
gain along that same path. It then really tries out at most one other version, on that version's own lessons, and keeps it only if a separate test
shows a gain of more than one point.</p>""",
            """<p><b>Their result.</b> Compared with Iterative RFT, which always trains in the same way, the gains over seven benchmarks added up to
28.4 points more for Qwen3-4B and 22.0 more for OLMo-3-7B. That is about 4 and 3 points per benchmark, on average.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A score shows what a model can do now. It doesn't show how good its next lessons will
be.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Version A has 60 points and gains 1 point per round. Version B has 50 points and gains 3 points per round. After how "
                                    "many whole rounds is B ahead for the first time?",
             "answer": "6.", "why": "After 5 rounds both have 65. After 6 rounds, A has 66 and B has 68.",
             "key": {"parts": [{"label": None, "value": 6, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“If the checker never lets a wrong answer through, the best version now is also the best one later.”",
             "answer": "False.", "why": "The kind of correct answers matters too. The paper proves that the order can still turn around.", "key": {"value": False}},
        ],
    },
    {
        "title": "Our test: quick or step by step",
        "segment": (45.8, 81.9),
        "figures": [{"t": 60.7, "caption": "Three versions of one tiny model."},
                    {"t": 81.6, "caption": "Average of 30 starting points, 3 runs each."}],
        "body": [
            """<p><b>Setup.</b> A tiny transformer gives the last digit of the sum of 2 to 9 digits. It can answer at once, or write every running
total first: for 7 + 5 + 9 + 4 that is 7, 2, 1, 5. From one starting point we make three versions. One trains only on quick answers, one only on
answers with steps, and one on whatever it wrote. Then each goes on for 96 rounds with its own checked answers.</p>""",
            """<p><b>Our guess.</b> Quick answers are better now (55% against 29%), but adding one digit at a time is easy to repeat on long lists. So we
built the task in such a way that steps could win later.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Result.</b> They didn't. After 96 rounds, the quick version was at 78% and the slow one at 56%. The slow version was never the best
one at any of the 30 starting points. Choosing by today's score gave 78.2% later. Choosing after a full trial of 96 rounds gave 78.1%, so the
long trial didn't help.</p>""",
            """<p><b>Chance.</b> We compared the choices on extra runs that hadn't been used for choosing. This matters: an earlier task gave many changes
of order, but no more than you would expect by chance. We dropped it, and wrote down the plan before the final run.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“It can happen” isn't “it happens here”. Test it on your own case, more than
once.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The model adds 8 + 6 + 3 + 9 with steps. It writes the last digit of every running total. What is the third digit it "
                                    "should write?",
             "answer": "7.", "why": "The running totals are 8, 14, 17 and 26, so it writes 8, 4, 7, 6.",
             "key": {"parts": [{"label": None, "value": 7, "tol": 0, "unit": None}]}},
            {"kind": "tf", "q": "“Our test shows that the paper is wrong.”",
             "answer": "False.", "why": "We used a tiny model and one task that we built ourselves, and we didn't run the paper's method.", "key": {"value": False}},
        ],
    },
    {
        "title": "Two traps",
        "segment": (82.4, 128.0),
        "figures": [{"t": 94.9, "caption": "One run: the score rises while the steps disappear."},
                    {"t": 108.3, "caption": "The same lessons make the versions alike."}],
        "body": [
            """<p><b>Trap 1: a jump for another reason.</b> In some runs, the slow version suddenly got much better. We first hoped that it had
mastered the steps. But in 34 of 90 runs, it gave mostly quick answers at the end. Those runs reached 79% on average, and the other 56 runs 42%. The
checker only looks at the result. When a few quick answers were right, they became lessons, and quick answers took over.</p>""",
            """<p><b>Trap 2: the same lessons for all.</b> It would be cheaper to make one set of lessons and to use it for every version. We did
this with the lessons of the third version, which are quick answers. All three versions ended at 79%, and the slow one gave up its steps in the first
round. Choosing in this way was 5 points worse than using today's score.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>And the paper?</b> PRELUDE uses a shared path only for a prediction, and then checks its choice on the version's own lessons. The
authors also report that shared and own lessons named a different best version in 6 of 9 comparisons.</p>""",
            """<p><b>What to do.</b></p><ul><li>Let each version make its own lessons in a trial.</li><li>Repeat the trial a few times, and judge
on runs that you didn't use for choosing.</li><li>Look at how the model answers, not only at its score.</li></ul>""",
            """<div class="box key"><b class="t">Key idea</b>When a score jumps, ask what changed. It may not be the thing you wanted to
improve.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In 34 of 90 runs, the slow version gave mostly quick answers at the end. What percentage is that? (nearest whole "
                                    "percent)",
             "answer": "38%.", "why": "34 / 90 = 0.378.", "key": {"parts": [{"label": None, "value": 38, "tol": 0.5, "unit": "%"}]}},
            {"kind": "tf", "q": "“All versions reach 79% with the same lessons, so each would also reach 79% with its own.”",
             "answer": "False.", "why": "With its own lessons, the slow version reached only 56%.", "key": {"value": False}},
        ],
    },
]
