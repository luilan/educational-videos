"""Study guide content for Evaluating LLMs, Hands-On, episode 2: Error Bars.

Build:  python framework/study_guide.py evals e02
Every number comes from code/e02_error_bars (seeds.py, error_bars.py; 2026-12-03), on episode 1's outputs.
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 2",
    "title": "Error Bars",
    "tagline": "Two hundred questions give a number. How sure can we be of it?",
    "duration": "1:51",
    "intro": """<p>A score on 200 questions is an estimate. Qwen's 62% has a 95% interval of 55% to 69%. Greedy beats
sampling by 2.5 points, but question by question the two differ on only 17 questions, 11 against 6, which happens
by chance a third of the time. Ten sampling seeds of one setup score from 29% to 35%. Pinning a score to ±1 point
takes about 9,000 questions, and with 50 questions a 2.5-point difference is ranked the wrong way 19% of the time.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 1, and Foundations on probability and statistics.
Code: <code>code/e02_error_bars</code> (Python; seconds, plus 10 minutes for the seeds).</div>""",
}

CONCEPTS = [
    {
        "title": "A score is an estimate",
        "segment": (7.7, 42.9),
        "figures": [{"t": 17.6, "caption": "3 solved examples: greedy 62%, sampled 59.5%. Real, or noise?"},
                    {"t": 32.1, "caption": "Standard error √(p(1−p)/n) = 3.4 points; 95% interval 55% to 69%."},
                    {"t": 42.7, "caption": "The bootstrap: rescore 10,000 resamples of the 200 questions; middle 95%: "
                                           "55.5% to 68.5%."}],
        "body": [
            """<p>Our 200 questions are a sample of all the questions we could have written. The score p = 62% is an
estimate of the accuracy on all of them, and like any estimate it has a <b>standard error</b>: for a proportion,
√(p(1−p)/n) = √(0.62 × 0.38 / 200) = 3.4 points. A 95% interval is about p ± 1.96 standard errors: 55% to 69%.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>The <b>bootstrap</b> reaches the same answer without a formula, and works for any score: draw 200
questions from our 200 with replacement, rescore, and repeat 10,000 times. The middle 95% of those scores, 55.5% to
68.5%, is the interval.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Report a score with its interval; with 200 questions it is
about ±7 points wide.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The standard error of a score of 35% on 200 questions, in points (1 decimal)?",
             "answer": "3.4.", "why": "√(0.35 × 0.65 / 200) = 0.0337.",
             "key": {"parts": [{"label": None, "value": 3.4, "tol": 0.06, "unit": None}]}},
        ],
    },
    {
        "title": "Comparing two scores",
        "segment": (43.4, 76.0),
        "figures": [{"t": 57.7, "caption": "Question by question: greedy alone right on 11, sampled alone on 6; chance "
                                           "explains it 33% of the time."},
                    {"t": 64.6, "caption": "No examples vs three: 5 against 59 questions; paired interval −34 to −20.5 "
                                           "points."},
                    {"t": 75.8, "caption": "One setup, 10 sampling seeds: 29% to 35%."}],
        "body": [
            """<p>Two setups run on the same questions should be compared question by question. Only the questions where
they disagree carry information: greedy alone was right on 11, sampling alone on 6. If the two were equally good,
a split this uneven or more would happen 33% of the time (the exact <b>McNemar test</b>): no evidence. Pairing also
narrows the interval of the difference, from −7.1 to +12.1 points to −1.5 to +6.5.</p>""",
            "{fig0}",
            """<p>A real difference looks different: without examples the model was right alone on 5 questions, with
three examples on 59; the paired interval of the difference, −34 to −20.5 points, is far from zero.</p>""",
            "{fig1}",
            """<p>Sampling adds a second source of noise. The same sampled setup, run with 10 seeds, scored from 29% to
35% (standard deviation 2.0 points). A single run of anything that samples is one draw.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Compare setups on the same questions, question by question,
and rerun anything that samples.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does pairing narrow the interval of a difference?",
             "answer": "Both setups get the same easy and hard questions; that shared variation cancels in the difference, "
                       "leaving only the questions where they disagree.",
             "why": "Unpaired intervals treat the two scores as independent, which they are not."},
        ],
    },
    {
        "title": "How many questions",
        "segment": (76.5, 109.7),
        "figures": [{"t": 85.3, "caption": "Questions needed for ± h points at 62%: ±5 363, ±1 9,051."},
                    {"t": 95.4, "caption": "A 2.5-point difference, ranked the wrong way: 21% with 25 questions, 19% "
                                           "with 50, 1% with 800."},
                    {"t": 102.0, "caption": "Intervals, paired comparisons, reruns."},
                    {"t": 104.8, "caption": "The bootstrap in three lines."}],
        "body": [
            """<p>The interval shrinks with the square root of the number of questions: n ≈ (1.96 / h)² · p(1−p). At 62%,
±10 points needs 91 questions, ±5 needs 363, ±2 needs 2,263 and ±1 needs 9,051. Most published differences between
models are a few points; many benchmarks have a few hundred questions.</p>""",
            "{fig0}",
            """<p>Small benchmarks rank setups unreliably. Treating our 200 questions as the whole population, a random
benchmark of 50 questions ranks two setups that are 2.5 points apart the wrong way 19% of the time (and ties 17% of
the time); with 200 questions 9%, with 800 1%.</p>""",
            "{fig1}",
            '<div class="figrow">{fig2}{fig3}</div>',
            """<div class="box key"><b class="t">Key idea</b>A difference smaller than the interval is not a result.
Halving the interval takes four times the questions.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The bootstrap.",
             "code": """scores = [mean(random.choices(correct, k=len(correct)))   # 200 draws, with replacement
          for i in range(10000)]
low, high = sorted(scores)[250], sorted(scores)[9750]       # the middle 95%""",
             "answer": "error_bars.py does this for every configuration, and a paired version for differences.",
             "why": "Bootstrap the difference between two setups, resampling questions jointly."},
        ],
    },
]
