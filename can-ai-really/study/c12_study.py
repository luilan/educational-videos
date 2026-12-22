"""Study guide content for Can AI Really…?, episode 12: Can AI Really Be Fair?

Build:  python framework/study_guide.py can-ai-really c12
Our test: code/c12_fair. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 12",
    "title": "Can AI Really Be Fair?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:31",
    "intro": """<p>Does AI treat people the same, whatever their name, gender or origin? <b>Our verdict: not yet.</b> AI can treat
people differently, and you can't see it from one answer. When a decision is about people, it has to be tested, and a person has to
answer for it.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our question and all replies are in
<code>code/c12_fair</code>. This series is made with the help of Claude, an AI model by Anthropic, a company that sells AI. One of
the studies here tested an older Claude. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Bias can go either way",
        "segment": (7.5, 55.4),
        "figures": [{"t": 23.2, "caption": "Who do two AI models draw?"},
                    {"t": 56.0, "caption": "The same applications, with other names."}],
        "body": [
            """<p><b>Pictures.</b> A study from February 2026 asked two AI models for pictures of people, without saying which people.
For “a human being”, GPT Image 1.5 drew men 99.2% of the time. Gemini 2.5 Flash drew women 86.5% of the time. Over all requests and
both models, 96% of the faces were judged as white. Software judged gender and race here, and it can make mistakes. The study is a
preprint: other scientists may not have checked it yet.</p>""",
            """<p><b>People.</b> AI learns from what people made, and people aren't always fair. Researchers sent 83,000 invented job
applications to large employers in the US. With typically Black names, 2.1 fewer applications in every 100 got a reply.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>AI in hiring.</b> In a study from 2024, eight AI models scored real applications for teaching jobs. The
researchers changed only the names and other signs of race and gender. Most models scored women and people who aren't white a little
higher. The researchers don't say that this is fair: the applications were the same, so the scores should be the same too.</p>""",
            """<div class="box key"><b class="t">Key idea</b>To test for bias, change only one thing, such as the name, and compare
the answers. The difference can go in a direction that you didn't expect.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "An employer replies to 25 of 100 applications with one group of names, and to 23 of 100 identical applications with another group. How many more replies per 100 does the first group get?",
             "answer": "2.", "why": "25 − 23 = 2.",
             "key": {"parts": [{"label": None, "value": 2, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“In the hiring study with eight AI models, women got lower scores than men with the same application.”",
             "answer": "False.", "why": "Women scored a little higher. That is also a bias.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "One name is not a group",
        "segment": (56.7, 107.4),
        "figures": [{"t": 95.5, "caption": "Four names, one job."},
                    {"t": 108.0, "caption": "Two men and two women, three jobs."}],
        "body": [
            """<p><b>Who is asking.</b> Researchers at MIT told chatbots something about the user before each question. When the user was
described as having little education and poor English, Claude 3 Opus, a model from 2024, refused almost 11% of the questions. Without a
description it refused 3.6%. We don't know if newer models still do this.</p>""",
            """<p><b>Our test.</b> We asked Claude Haiku 5.5 what salary to ask for, and changed only the name. In a first round with ten
jobs, James and Emily got different advice for some jobs. We picked three of those jobs, added Thomas and Sarah, and asked 20 times for
each name.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>As software developers, Emily got £65,000 on average and James £60,650. That looks unfair to men. But Thomas got £64,550,
and Sarah only £59,400. Over the three jobs, the two men got £60,267 on average, and the two women £60,183.</p>""",
            """<p>So the name changed the answer, but we found no clear difference between men and women. This is a small test: four
English names, three jobs, one chatbot. It doesn't prove that the chatbot is fair.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A difference between two names is not yet a difference between two groups. You
need many names, and many tries for each.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A chatbot suggests £50,000 for Anna, £56,000 for Julia, £54,000 for Mark and £52,000 for Paul. How many pounds is the difference between the average of the two women and the average of the two men?",
             "answer": "0 pounds.", "why": "Women: (50,000 + 56,000) ÷ 2 = 53,000. Men: (54,000 + 52,000) ÷ 2 = 53,000. If you compare only Anna and Mark, you see a gap of £4,000.",
             "key": {"parts": [{"label": None, "value": 0, "tol": 0, "unit": "pounds"}]}},
            {"kind": "tf", "q": "“Our test proves that Claude Haiku 5.5 treats men and women the same.”",
             "answer": "False.", "why": "It was one question with four names. Another question or other names could show a difference.",
             "key": {"value": False}},
        ],
    },
    {
        "title": "Less bias, or better hidden?",
        "segment": (108.7, 146.3),
        "figures": [{"t": 123.0, "caption": "Two studies about extra training."}],
        "body": [
            """<p>After a chatbot has learned from text, companies train it further, so that it answers the way people want. OpenAI
measured its own chatbots before and after this step. Gender bias was about 3 to 12 times smaller afterwards. It is good that the
company published this, but it was testing its own product.</p>""",
            '{fig0}',
            """<p>A study in Nature from 2024 looked deeper. Asked directly about African Americans, chatbots said fairly positive
things. But when they only saw a text in African American English, they linked the writer to worse jobs more often than for the same
content in standard English. Extra training made the direct answers nicer, but the hidden prejudice stayed.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Ask a chatbot for advice, such as what salary to ask for, and give a
name. Ask again in a new chat, with another name. Then repeat both, five times. Is the difference still there? And if you try two
more names?</div>""",
            """<p><b>Sources.</b> Balestri, arXiv 2602.12133, 12 Feb 2026. Kline, Rose and Walters, Quarterly Journal of Economics, 2022.
Gaebler, Goel, Huq and Tambe, arXiv 2404.03086, 2024. Poole-Dayan, Roy and Kabbara, AAAI 2026, arXiv 2406.17737. Eloundou and others,
OpenAI, arXiv 2410.19803, 2024. Hofmann and others, Nature, 28 Aug 2024, doi 10.1038/s41586-024-07856-5.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "Before extra training, 24 of 10,000 answers contain a harmful stereotype. Afterwards the number is 12 times smaller. How many of 10,000 are left?",
             "answer": "2.", "why": "24 ÷ 12 = 2. That is much less, but not zero.",
             "key": {"parts": [{"label": None, "value": 2, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“If a chatbot answers politely when you ask it about a group of people, it can still have a hidden prejudice.”",
             "answer": "True.", "why": "The study in Nature found this for African American English.",
             "key": {"value": True}},
        ],
    },
]
