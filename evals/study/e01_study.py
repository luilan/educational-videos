"""Study guide content for Evaluating LLMs, Hands-On, episode 1: What Is an Eval?

Build:  python framework/study_guide.py evals e01
Every number comes from code/e01_what_is_an_eval (make_bench.py, run_eval.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 1",
    "title": "What Is an Eval?",
    "tagline": "One model, one benchmark, scores from 0 to 97 percent",
    "duration": "1:46",
    "intro": """<p>A benchmark score looks like a fact about a model. We wrote 200 arithmetic word problems and ran one
model, Qwen2.5-0.5B-Instruct, on them in 12 reasonable ways, scoring each run four reasonable ways. The 48 scores range
from 0% to 97%. The prompt moves it from 35% to 97%, a token limit from 97% to 0%, the way the answer is read from 20.5%
to 97%, sampling by a point and a half. A score belongs to the whole setup, not to the model.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> How LLMs Work (prompts, decoding). Code:
<code>code/e01_what_is_an_eval</code> (Python with PyTorch and transformers; about 40 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "An eval is a pipeline",
        "segment": (7.7, 41.8),
        "figures": [{"t": 18.7, "caption": "One model, the same 200 questions, 48 ways to run and score them: 0% to 97%."},
                    {"t": 30.8, "caption": "Our benchmark: 200 arithmetic word problems from 4 templates; every answer known."},
                    {"t": 41.6, "caption": "An eval = questions → prompt → decoding → token limit → reading the answer → "
                                           "scoring."}],
        "body": [
            """<p>A benchmark score is usually reported as one number: “model X gets 62% on benchmark Y”. To see what that
number depends on, we built a benchmark we fully control: 200 arithmetic word problems from four templates (one step,
multiplication, two steps, and one step with a distracting extra number), 50 of each, generated with a fixed seed. We
know every answer, and no model can have seen these questions in training.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>An <b>eval</b> is more than the questions. It is a pipeline: the questions, the <b>prompt</b> wrapped around
each one, the <b>decoding</b> rule (greedy or sampled), a <b>token limit</b>, a way to <b>read the answer</b> out of
the text, and a way to <b>score</b> it. Each stage involves choices, and none of them is fixed by “the benchmark”.</p>""",
            "{fig2}",
            """<div class="box key"><b class="t">Key idea</b>A benchmark score is the output of a pipeline; the model is
only one of its inputs.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why write our own questions instead of using a public benchmark?",
             "answer": "We know every answer and can be sure the model never saw the questions in training.",
             "why": "Public benchmarks may be in the training data (episode 6)."},
        ],
    },
    {
        "title": "Every choice moves the score",
        "segment": (42.3, 84.2),
        "figures": [{"t": 52.0, "caption": "The prompt: just the number 35%, three solved examples first 62%, step by step 97%."},
                    {"t": 59.6, "caption": "The token limit: step by step cut at 24 tokens never reaches a number: 0%."},
                    {"t": 73.1, "caption": "Reading the answer: the model put its answer in a box; only the requested "
                                           "'Answer:' line gives 20.5%, the last number 97%."},
                    {"t": 84.0, "caption": "Decoding: greedy 35.0%, sampled at temperature 0.7 33.5%."}],
        "body": [
            """<p><b>The prompt.</b> Asked for just the number, the model gets 35% (by the last number in its output);
after three solved examples, 62%; told to think step by step, 97%. Direct answers fail mostly on two-step problems
(4%) and on problems with a distracting number (20%).</p>""",
            "{fig0}",
            """<p><b>The token limit.</b> Step-by-step answers are long. With at most 24 new tokens the model is still
explaining when it is cut off, and no answer is ever reached: 0%.</p>""",
            "{fig1}",
            """<p><b>Reading the answer.</b> We asked for a final line “Answer: &lt;number&gt;”. In 66% of outputs the model
wrote <code>\\boxed{72}</code> instead, a habit from its training. Score only the line we asked for and it gets 20.5%;
take the last number in the output and it gets 97%. Neither is wrong: one measures arithmetic plus following the
format, the other arithmetic alone.</p>""",
            "{fig2}",
            """<p><b>Decoding.</b> Sampling at temperature 0.7 instead of greedy decoding lowers the direct score from 35.0%
to 33.5%. Whether that small difference is real is the subject of episode 2.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>Report every choice of the pipeline, and compare models only
under the same choices.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "How many of the 200 questions does the step-by-step prompt answer correctly by the last "
                                    "number (97%)?",
             "answer": "194.", "why": "0.97 × 200 = 194.",
             "key": {"parts": [{"label": None, "value": 194, "tol": 0.5, "unit": None}]}},
        ],
    },
    {
        "title": "A score belongs to the setup",
        "segment": (84.7, 104.0),
        "figures": [{"t": 96.2, "caption": "All 48 scores: 12 ways to run × 4 ways to read the answer."},
                    {"t": 99.4, "caption": "The same output, read three ways."}],
        "body": [
            """<p>Put together, the 12 ways to run the model and the 4 ways to read its answers give 48 scores between 0%
and 97%. Every one of the choices is reasonable, and published results differ in exactly these choices. A score
belongs to the whole setup, not to the model.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Before comparing two numbers, check that the prompt, decoding,
token limit and scorer are the same.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Three readers for one output.",
             "code": """strict = out.strip() == str(answer)               # the whole output is the number
last   = numbers(out)[-1] == answer                 # the last number written
tagged = re.search(r"Answer:\\s*(-?\\d+)", out)      # only the line we asked for""",
             "answer": "run_eval.py applies these (and 'first number') to every saved output; outputs.json keeps them "
                       "for re-scoring.",
             "why": "Add a reader that accepts \\boxed{N}: how close does it get to the last-number score?"},
        ],
    },
]
