"""Study guide content for Can AI Really…?, episode 5: Can AI Really Do Maths?

Build:  python framework/study_guide.py can-ai-really c05
Our numbers: code/c05_maths (21 Dec 2026). Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 5",
    "title": "Can AI Really Do Maths?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:21",
    "intro": """<p>AI has solved every problem of the Maths Olympiad, and chatbots still get everyday sums wrong. It
depends on how the answer is made: in its head, on paper, or with a calculator. <b>Our verdict: yes.</b> At its best it
beats almost all of us. But when a number matters, ask for a calculator, and check that it is doing the right sum.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our questions and every reply are in
<code>code/c05_maths</code>. This series is made with the help of Claude, an AI model by Anthropic, and this episode
tests Claude, so check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Gold medals and wrong sums",
        "segment": (7.4, 50.3),
        "figures": [{"t": 34.7, "caption": "Each yellow dot is a student who solved all six problems in 2026."},
                    {"t": 50.1, "caption": "Two of the 500 questions, and the best score of the five chatbots."}],
        "body": [
            """<p>The International Mathematical Olympiad has six very hard problems. In 2025, Google DeepMind's AI solved
five of them, for 35 of 42 points, exactly the score needed for gold. In 2026, an AI by the Chinese company Xiaohongshu
solved all six. Both were marked by the contest's graders. Of the 666 students who took part in 2026, seven solved all
six. The 2026 AI could also write and run code, which students can't.</p>""",
            """<p>In November 2025, Omni Calculator, a company that makes online calculators, published a test of five
chatbots on 500 everyday problems. They got between 45% and 63% right. Most mistakes were in the arithmetic or the
rounding. In the company's 2026 update, the best chatbot got nearly three quarters right.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Key idea</b>Being able to solve very hard problems doesn't mean getting every
easy one right.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The best chatbot got 63% of the 500 everyday problems right. How many is that?",
             "answer": "315.", "why": "500 × 0.63 = 315. It got the other 185 wrong.",
             "key": {"parts": [{"label": None, "value": 315, "tol": 0, "unit": "problems"}]}},
            {"kind": "tf", "q": "“An AI that solves Olympiad problems can be trusted with any simple sum.”",
             "answer": "False.", "why": "They are different tests. What matters is how the answer to your sum was made.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "In its head, or on paper",
        "segment": (50.8, 89.6),
        "figures": [{"t": 67.0, "caption": "Answering at once. The first digits are right, the rest are not."},
                    {"t": 76.3, "caption": "The same model, working step by step."}],
        "body": [
            """<p>We made a small open model, Qwen3-4B, multiply numbers at once, with no working. It got 20 of 20 right
with two digits, 10 of 20 with three, 1 of 20 with four and none with five. Its wrong answers often look right, because
they start with the right digits.</p>""",
            """<p>Then we let the same model write out its steps. With four digits it went from 1 right to 17. Writing helps
because each step is small, and the model can read its earlier steps instead of guessing the whole answer.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Many of today's chatbots write such steps before they reply, and you may not see them. Claude Haiku 5.5, with
no calculator, got all 170 of our sums right: multiplications of up to ten digits and shopping lists of up to 60 prices.
The longer the sum, the more it wrote first.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A chatbot that works step by step gets far more sums right than one
that answers at once.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“The small model learned more maths between the two tests.”",
             "answer": "False.", "why": "It was the same model. The only change was that it could write out its steps.",
             "key": {"value": False}},
            {"kind": "tf", "q": "“A wrong answer from a chatbot can start with the right digits.”",
             "answer": "True.", "why": "3,756,223,499 looks close to 3,757,671,249, but it is more than a million off.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "The calculator, and the right sum",
        "segment": (90.1, 135.2),
        "figures": [{"t": 102.2, "caption": "Fifteen-digit numbers. The bars show how much the model wrote."},
                    {"t": 114.9, "caption": "The same question, two different rules."}],
        "body": [
            """<p>With 15-digit numbers and no calculator, Claude Haiku got 9 of 10 right. In the reply with the mistake, it
told us to check the answer with a calculator. When we gave it one, it got 10 of 10 and wrote about twenty times less.
(With 20 digits it got 10 of 10 both ways, so mistakes are rare, but you can't tell when one is coming.)</p>""",
            """<p>A calculator only does the sum it is given. In the Omni study, one question asked how heavy a 3 kg puppy, six
weeks old, would be as an adult. The chatbot DeepSeek used the rule that such a puppy weighs a quarter of the adult, and
said 26 pounds. The study divided the weight by the age in weeks and multiplied by 52: 57 pounds. Both are rules of thumb,
which is one more reason to ask which rule was used.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<div class="box key"><b class="t">Try it yourself</b>Ask a chatbot to multiply two five-digit numbers. Ask again
and add “use a calculator”. Check both on your phone. If both are right, try longer numbers. Some phones round very long
results, so stop when yours does.</div>""",
            """<p><b>Sources.</b> Google DeepMind, 21 Jul 2025. China Daily, 24 Jul 2026, and the dots team's page on
dots-note-3.0. Student results: imo-official.org. Omni Calculator, <i>The ORCA Benchmark</i>, arXiv 2511.02589, Nov 2025,
and its 2026 update. Our tests: 21 Dec 2026, a small set of plain sums; other models will give other numbers.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Use the study's rule on another puppy: 4 kg at 8 weeks old. Divide the weight by the age in "
                                    "weeks, then multiply by 52. How many kg will the adult weigh?",
             "answer": "26 kg.", "why": "4 ÷ 8 = 0.5, and 0.5 × 52 = 26.",
             "key": {"parts": [{"label": None, "value": 26, "tol": 0, "unit": "kg"}]}},
            {"kind": "tf", "q": "“If a chatbot uses a calculator, its answer must be right.”",
             "answer": "False.", "why": "The arithmetic will be right, but it may have chosen the wrong sum.",
             "key": {"value": False}},
        ],
    },
]
