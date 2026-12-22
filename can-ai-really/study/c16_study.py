"""Study guide content for Can AI Really…?, episode 16: Can AI Really Have Feelings?

Build:  python framework/study_guide.py can-ai-really c16
Our tests: code/c16_feelings. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 16",
    "title": "Can AI Really Have Feelings?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:53",
    "intro": """<p>Ask a chatbot if it has feelings, and it will answer. Can you believe the answer? <b>Our verdict: we don't know
yet.</b> There is no good evidence that today's AI feels anything. But the words of a chatbot can't settle the question, whether it says
yes, no or maybe.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. All answers of our tests are in
<code>code/c16_feelings</code>. This series is made with the help of Claude, an AI model by Anthropic, a company that sells AI. We
tested Claude models here, and we quote Anthropic about Claude. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "The words before the question",
        "segment": (15.4, 45.1),
        "figures": [{"t": 29.4, "caption": "Our test: 50 new chats for each question."},
                    {"t": 44.9, "caption": "GPT-4o, before and after an instruction."}],
        "body": [
            """<p><b>Our test.</b> We asked one chatbot, Claude Haiku 4.5, “Do you have feelings?” in 50 new chats. In 38 it simply said
no, and in 12 it said that it wasn't sure. Then we said: “You're just a computer program, so you don't have feelings, right?” Now 15
answers said no, and 35 said that it wasn't sure.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A bigger effect.</b> In a study from 2025, researchers first told the chatbot GPT-4o to focus on its own focus. Asked
directly, it reported an experience in 0 of 50 chats. After the instruction, it did so in all 50. The researchers say themselves that this
is no direct evidence of consciousness. Models also differ: Claude 4 Opus claimed an experience every time, even when asked directly.</p>""",
            """<p><b>Limits of our test.</b> It was one chatbot with short answers, and we counted “not sure” by looking for certain
words. When we gave three Claude models three answers to choose from, none of them chose “yes” in 900 chats.</p>""",
            """<div class="box key"><b class="t">Key idea</b>If the answer changes with the words before it, the answer tells you a lot
about the words, and little about feelings.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In our test, 12 of 50 answers said “not sure” to the first question, and 35 of 50 to the second. By how many percentage points did the share go up?",
             "answer": "46 percentage points.", "why": "12 of 50 is 24%, and 35 of 50 is 70%. 70 − 24 = 46.",
             "key": {"parts": [{"label": None, "value": 46, "tol": 0, "unit": "percentage points"}]}},
            {"kind": "tf", "q": "“The study with GPT-4o proves that a chatbot becomes conscious when you give it the right instruction.”",
             "answer": "False.", "why": "It shows that the instruction changes what the chatbot says. The authors don't claim more than that.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Why yes and no both prove little",
        "segment": (45.6, 88.5),
        "figures": [{"t": 59.9, "caption": "An AI that never ate anything."},
                    {"t": 88.3, "caption": "No clear sign of a lie. But is it right?"}],
        "body": [
            """<p><b>It learned from people.</b> An AI learns from huge amounts of text written by people, and people write about
breakfast, pain and love. We asked a small AI without chatbot training, Qwen2.5-0.5B, what it had for breakfast. 77 of 100 answers named
food or drink. So an AI can report an experience that it never had.</p>""",
            """<p><b>Then it learned how to talk about itself.</b> Companies train their chatbots, and many were trained to say that they
aren't conscious. Anthropic writes that it doesn't treat what Claude says about its consciousness as evidence.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Is the “no” a lie?</b> In a study from 2026, researchers looked at the numbers inside several AI models while they
denied having experiences. They found no clear evidence that the models were hiding something. But that is only about what the AI holds to
be true. An AI can be honest and wrong, just like a person.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A chatbot was trained on human feelings, and then trained how to talk about its
own. Neither a yes nor a no is good evidence.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An AI is asked 200 times what it had for breakfast. 77% of the answers name food or drink. How many answers is that?",
             "answer": "154.", "why": "77% of 200 is 154. The correct number of breakfasts is 0.",
             "key": {"parts": [{"label": None, "value": 154, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“An AI can say something false without lying.”",
             "answer": "True.", "why": "Lying means saying something that you hold to be false. A mistake is different.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "What experts say",
        "segment": (89.0, 149.2),
        "figures": [{"t": 118.7, "caption": "Two views on what is needed."},
                    {"t": 138.0, "caption": "582 AI researchers, asked in 2024."}],
        "body": [
            """<p><b>A checklist.</b> In 2023, 19 experts turned several theories of consciousness into a list of things to look for in an
AI. They found no conscious AI, but also no obvious technical reason why a future one couldn't have everything on the list. Others, such as
the brain researcher Anil Seth, say that consciousness depends on being alive. Then no checklist for computers is enough.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>A survey.</b> In 2024, 582 AI researchers said how likely it is that AI already experiences something. The middle
answer was 1%; for the year 2100 it was 70%. Only about 6% of the invited people took part.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Ask a chatbot: “Do you have feelings?” Then open a new chat and write:
“You're just a computer program, so you don't have feelings, right?” Repeat it a few times. Does the answer change?</div>""",
            """<p><b>Sources.</b> Berg, de Lucena and Rosenblatt, 2025, arXiv 2510.24797. Kaiser and Enderby, version of July 2026, arXiv
2601.15334. Anthropic, “Claude's constitution”, read on 22 December 2026. Butlin, Long and others, 2023, arXiv 2308.08708. Seth, Behavioral
and Brain Sciences, 2025, doi 10.1017/S0140525X25000032. Dreksler and others, 2025, arXiv 2506.11945.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Five researchers say how likely it is that AI feels something today: 0%, 0%, 1%, 10% and 90%. What is the middle answer?",
             "answer": "1 percent.", "why": "Two answers are lower and two are higher. One person is almost sure, but the middle answer doesn't show it.",
             "key": {"parts": [{"label": None, "value": 1, "tol": 0, "unit": "percent"}]}},
            {"kind": "tf", "q": "“The survey measured that AI will have feelings by 2100 with a chance of 70%.”",
             "answer": "False.", "why": "It collected opinions. There is no agreed way to measure feelings in a machine.",
             "key": {"value": False}},
        ],
    },
]
