"""Study guide content for Evaluating LLMs, Hands-On, episode 3: The Prompt Changes the Score.

Build:  python framework/study_guide.py evals e03
Every number comes from code/e03_prompt_sensitivity (formats.py, analyze.py; 2026-12-03).
"""

LESSON = {
    "series": "Evaluating LLMs, Hands-On",
    "label": "Episode 3",
    "title": "The Prompt Changes the Score",
    "tagline": "Same model, same questions, different wording",
    "duration": "1:37",
    "intro": """<p>Twelve reasonable prompt formats for the same 200 questions give Qwen2.5-0.5B-Instruct anywhere from 0%
to 60%. Without examples, the answer label alone decides whether the model answers or starts explaining (31% against
1%). Three solved examples bring every format to 53.5–60%, yet plain text still beats the chat template by about four
points. And whether the chat model beats its base version depends on the format: averaged over six formats it leads by
2.6 points, an interval that includes zero.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episodes 1 and 2. Code: <code>code/e03_prompt_sensitivity</code>
(Python with PyTorch and transformers; about 25 minutes on a CPU).</div>""",
}

CONCEPTS = [
    {
        "title": "Twelve reasonable formats",
        "segment": (7.7, 48.7),
        "figures": [{"t": 15.0, "caption": "Qwen2.5-0.5B-Instruct, 200 questions, 12 prompt formats: 0% to 60%."},
                    {"t": 28.5, "caption": "3 labels × no or 3 examples × chat template or plain text; 12 tokens to answer."},
                    {"t": 41.7, "caption": "No examples: after “Q: … A:” 31%, after “Question: … Answer:” 1%."},
                    {"t": 48.5, "caption": "With three solved examples every format scores 53.5–60%."}],
        "body": [
            """<p>Prompt formats differ in details nobody would call important: whether the question is labelled
“Q:” or “Question:”, whether a few solved examples come first, whether the text goes through the chat template.
Sclar et al. (2023) showed that such spurious features move benchmark scores by many points. We built 12 formats from
three label pairs (Q:/A:, Question:/Answer:, Problem:/Solution:), no or three solved examples, and the chat template or
plain text, and gave the model 12 tokens to state the number.</p>""",
            "{fig0}",
            "{fig1}",
            """<p>Without examples, the label alone decides how the model reacts. After “A:” it often gives the number at
once: 31%. After “Answer:” it starts to explain (“To find out how many…”) and runs out of tokens: 1%. On 60 questions
only the short label worked; on none only the long one.</p>""",
            "{fig2}",
            """<p>Three solved examples show the model the expected format, and every format with examples lands between
53.5% and 60%.</p>""",
            "{fig3}",
            """<div class="box key"><b class="t">Key idea</b>The format is part of the measurement; examples reduce, but do
not remove, its effect.</div>""",
        ],
        "exercises": [
            {"kind": "short", "q": "Why does a 12-token limit make the label matter so much?",
             "answer": "If the label invites an explanation, the model spends its tokens explaining and never states the "
                       "number; a short label invites the number first.",
             "why": "Format and token limit interact (episode 1)."},
        ],
    },
    {
        "title": "Which differences are real",
        "segment": (49.2, 79.0),
        "figures": [{"t": 59.5, "caption": "Averaged over the three labels, plain text beats the chat template by about 4 "
                                           "points for both models; intervals above zero."},
                    {"t": 78.8, "caption": "Instruct vs base by format: −1.0 to +6.0 points; averaged +2.6, interval −0.4 "
                                           "to +5.5."}],
        "body": [
            """<p>With twelve formats and two models there are many possible comparisons, and the largest of them will
look impressive by chance. So we decided the questions before looking: does the wrapper matter, and is the chat
model better? Each is answered by averaging over formats and bootstrapping over the 200 questions (each question keeps
all its formats together, because they are not independent).</p>""",
            """<p>The wrapper matters: averaged over the three labels, plain text beats the chat template by 4.3 points for
the chat model (95% interval +0.8 to +8.0) and 4.2 for the base model (+1.0 to +7.7).</p>""",
            "{fig0}",
            """<p>The model comparison does not settle. Format by format, the chat-tuned model is between 1.0 point behind
and 6.0 points ahead of the base model. Averaged over the six formats with examples it leads by 2.6 points, with an
interval from −0.4 to +5.5. Report only one format, and either model can be made the winner.</p>""",
            "{fig1}",
            """<div class="box key"><b class="t">Key idea</b>Decide the comparison before looking, average over formats, and
treat the best-looking pair as a selection, not a finding.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "With six independent tests of models that are truly equal, what is the chance that at "
                                    "least one gives p < 0.05 (percent, nearest whole number)?",
             "answer": "26%.", "why": "1 − 0.95⁶ = 0.265.",
             "key": {"parts": [{"label": None, "value": 26, "tol": 0.6, "unit": "%"}]}},
        ],
    },
    {
        "title": "Report the spread",
        "segment": (79.5, 95.0),
        "figures": [{"t": 87.0, "caption": "Try several formats, report the spread, compare across all of them."},
                    {"t": 90.1, "caption": "One benchmark, twelve formats."}],
        "body": [
            """<p>A single format gives a single number that hides how much the format contributed. Running several
formats costs little more than running one, and it turns “the model scores 60%” into “the model scores 53.5–60% with
examples, and far less without”, which is what a reader needs.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Report a score as a range over reasonable formats.</div>""",
        ],
        "exercises": [
            {"kind": "code", "q": "<b>Try it yourself.</b> Twelve formats.",
             "code": """for wrapper in ("chat", "plain"):
    for shots in (0, 3):
        for q_label, a_label in [("Q:", "A:"), ("Question:", "Answer:"), ("Problem:", "Solution:")]:
            score(model, [build(q, q_label, a_label, shots, wrapper) for q in bench])""",
             "answer": "formats.py builds and scores all twelve for both models; analyze.py tests the differences.",
             "why": "Add a fourth label pair, or shuffle the order of the examples."},
        ],
    },
]
