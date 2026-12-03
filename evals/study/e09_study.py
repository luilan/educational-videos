"""Study guide content for Evaluating LLMs, Hands-On, episode 9: Calibration.

Build:  python framework/study_guide.py evals e09
Every number comes from code/e09_calibration (calib.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 9",
    "title": "Calibration",
    "tagline": "When the model is eighty percent sure, is it right eighty percent of the time?",
    "duration": "1:51",
    "intro": """<p>A calibrated model is right 80% of the time when it is 80% sure. On capital cities Qwen is: 97% right,
98% confident, a calibration error of 1.5 points. On arithmetic it is overconfident: 62% right but 74% sure, an error
of 12 points. Its confidence still separates right answers (89%) from wrong ones (48%), and one fitted temperature
brings the error on held-out questions from 11.5 to 3.6 points. Asked how sure it is, though, it always says 80–99,
whether right or wrong.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1, 2 and 5 (probabilities of answers). Code:
<code>code/e09_calibration</code> (Python with PyTorch and transformers; about 20 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Measuring calibration",
        "segment": (7.7, 40.2),
        "figures": [{"t": 16.2, "caption": "Accuracy: how often right. Calibration: does confidence match accuracy?"},
                    {"t": 29.5, "caption": "Reliability diagram: bins of confidence against the share of right answers; "
                                           "calibrated = on the diagonal."},
                    {"t": 40.0, "caption": "Capitals: 97% right, 98% confident; calibration error 1.5 points."}],
        "body": [
            """<p><b>Calibration</b> is whether a model's confidence can be taken at face value: among answers given with
80% confidence, about 80% should be right. It matters whenever confidence is used, for example to abstain, to ask a
human, or to rank answers.</p>""",
            "{fig0}",
            """<p>To measure it, take the probability the model gives its own answer, sort the answers into ten bins by
that confidence, and compare each bin's average confidence with the share of its answers that are right. Plotted, this
is a <b>reliability diagram</b>. The <b>expected calibration error</b> (ECE) is the average gap between the two,
weighted by how many answers fall in each bin.</p>""",
            "{fig1}",
            """<p>On episode 5's capital-city questions Qwen is right 97.0% of the time and 97.8% confident on average: a
calibration error of 1.5 points.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Calibration is measured separately from accuracy: a model can
be accurate and overconfident, or weak and well calibrated.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A bin holds 20 answers with average confidence 85%; 12 are right. Its gap, in points?",
             "answer": "25.", "why": "Accuracy 12/20 = 60%; 85 − 60 = 25.",
             "key": {"parts": [{"label": None, "value": 25, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "Overconfident, but informative",
        "segment": (40.7, 74.9),
        "figures": [{"t": 52.8, "caption": "Arithmetic: 62% right, 74% confident; 9 of 10 bins below the diagonal; error "
                                           "11.9 points."},
                    {"t": 63.6, "caption": "Confidence of right answers 89% on average, of wrong ones 48%."},
                    {"t": 74.7, "caption": "Stated confidence: always 80–99; 97.7 when right, 97.3 when wrong."}],
        "body": [
            """<p>On 400 arithmetic problems the model is right 61.8% of the time but 73.5% confident on average. Nine of
ten bins lie below the diagonal: <b>overconfidence</b>, with a calibration error of 11.9 points.</p>""",
            "{fig0}",
            """<p>Overconfident is not useless. Right answers get 89% confidence on average and wrong ones 48%: ranking
answers by confidence separates them well, even though the numbers themselves are too high.</p>""",
            "{fig1}",
            """<p>Asking the model is different. After each answer we asked “How sure are you that your answer is correct?
Reply with a number from 0 to 100.” It always answered 80, 95, 98 or 99: 97.7 on average when right, 97.3 when wrong.
This <b>verbal confidence</b> carries no information here; larger models do better, but it has to be measured, not
assumed.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>Probabilities and stated confidence are different signals;
test each against the truth.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "How can a model be poorly calibrated yet useful for flagging likely errors?",
             "answer": "If its confidence is lower for wrong answers than for right ones, ranking by confidence still "
                       "finds the errors, even if every number is too high.",
             "why": "Calibration is about the values; discrimination is about the order."},
        ],
    },
    {
        "title": "Recalibrating",
        "segment": (75.4, 109.6),
        "figures": [{"t": 89.3, "caption": "Temperature scaling (T = 1.4, fitted on half): error on the other half 11.5 → 3.6 "
                                           "points."},
                    {"t": 102.1, "caption": "Measure calibration; probabilities can be recalibrated; stated confidence "
                                            "carried nothing."},
                    {"t": 105.3, "caption": "The calibration error in code."}],
        "body": [
            """<p><b>Temperature scaling</b> (Guo et al., 2017) fixes overconfidence with one number: divide the model's
scores by T before the softmax. T is fitted on half the questions, to make the observed right and wrong answers as
likely as possible; here T = 1.4 (above 1 softens the probabilities). On the other half the calibration error drops
from 11.5 to 3.6 points. The ranking of answers does not change, only the numbers.</p>""",
            "{fig0}",
            '<div class="figrow">{fig1}{fig2}</div>',
            """<div class="box key"><b class="t">Key idea</b>Overconfident probabilities can often be recalibrated on held-out
data; check the result on data the temperature was not fitted on.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> The calibration error.",
             "code": """for lo in np.arange(0, 1, 0.1):                        # ten bins of confidence
    b = (conf >= lo) & (conf < lo + 0.1)
    ece += b.mean() * abs(right[b].mean() - conf[b].mean())""",
             "answer": "calib.py computes it for token and stated confidence, and after temperature scaling.",
             "why": "Try 5 and 20 bins: how much does the ECE depend on the binning?"},
        ],
    },
]
