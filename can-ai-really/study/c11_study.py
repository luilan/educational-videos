"""Study guide content for Can AI Really…?, episode 11: Can AI Really Be Trusted for Advice?

Build:  python framework/study_guide.py can-ai-really c11
Our test: code/c11_advice. Studies are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 11",
    "title": "Can AI Really Be Trusted for Advice?",
    "tagline": "Your opinion, built on facts",
    "duration": "2:24",
    "intro": """<p>People ask chatbots about their health, their rights and their money. Is the advice any good? <b>Our verdict:
partly.</b> AI often knows the answer. But it can't know what you left out, and it can make things up. For anything serious, check
with a professional.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our questions and all replies are in
<code>code/c11_advice</code>. This guide is not medical, legal or financial advice. This series is made with the help of Claude, an
AI model by Anthropic, a company that sells AI. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Knowing is not the same as helping",
        "segment": (7.5, 45.8),
        "figures": [{"t": 29.4, "caption": "The same chatbots, alone and with people."},
                    {"t": 46.1, "caption": "One missing detail, opposite advice."}],
        "body": [
            """<p>In a study from Oxford, doctors wrote ten medical stories. Three chatbots got the whole story, and named a right
condition in 95% of cases. Then 1,298 adults in the UK were given the stories. Some of them could ask one of the same chatbots. They
named a right condition in fewer than 34.5% of cases. People who used other ways, mostly a web search or what they already knew,
did better.</p>""",
            """<p>On what to do next, such as staying at home or calling an ambulance, people with and without a chatbot did about
the same.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>Why? People often left out details, and they didn't always pick the right idea from the reply. Two people
described almost the same dangerous headache. Only one said that it came suddenly, and only that person was told to get emergency
care. The study used chatbots from 2024, and newer ones may do better.</p>""",
            """<div class="box key"><b class="t">Key idea</b>A high score on a test shows what the AI knows. It doesn't show how well
it helps a person who doesn't know which details matter.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“In the Oxford study, people with a chatbot named a right condition more often than people without one.”",
             "answer": "False.", "why": "People without a chatbot did better at this, although the chatbots alone scored 95%.",
             "key": {"value": False}},
            {"kind": "number", "q": "Alone, a chatbot is right in 95 of 100 cases. People who use it are right in 34 of 100. How many cases are lost between the chatbot and the person?",
             "answer": "61.", "why": "95 − 34 = 61.",
             "key": {"parts": [{"label": None, "value": 61, "tol": 0, "unit": ""}]}},
        ],
    },
    {
        "title": "One detail can change the answer",
        "segment": (46.9, 72.3),
        "figures": [{"t": 63.8, "caption": "The same question, without and with the age."},
                    {"t": 72.7, "caption": "Our result: 60 replies to ten questions."}],
        "body": [
            """<p>We asked Claude Haiku 5.5 ten everyday questions from the UK about health, law and money. For each one, we knew a detail that
changes the answer, from a source like the NHS or GOV.UK. We asked three times without the detail and three times with it, always in
a new chat.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>With the detail, all 30 replies gave the right advice. Without it, 29 of 30 replies still named the case that
matters, but only as a side note. More examples: grapefruit juice is fine for most people, but not with the medicine simvastatin. A
will stays valid for years, but in England getting married cancels it.</p>""",
            """<p>This was a small test with well-known cases. Harder questions can go worse.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The chatbot doesn't know that the side note is about you. Give the
details first: age, medicines, country, dates, amounts. And read the reply to the end.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "You can put £20,000 a year into an ISA, a tax-free savings account. You already put in £15,000. How many pounds can you still add this year?",
             "answer": "5,000 pounds.", "why": "20,000 − 15,000 = 5,000. If you don't tell the chatbot about the first £15,000, it can't work this out.",
             "key": {"parts": [{"label": None, "value": 5000, "tol": 0, "unit": "pounds"}]}},
            {"kind": "tf", "q": "“In our test, most replies without the detail still contained the warning.”",
             "answer": "True.", "why": "29 of 30 did. The hard part is to notice that it is about you.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "Where it misleads, and where it helps",
        "segment": (73.4, 138.5),
        "figures": [{"t": 101.8, "caption": "A question with a mistake in it."},
                    {"t": 116.6, "caption": "AI checking the notes of clinic staff."}],
        "body": [
            """<p><b>Law.</b> A researcher, Damien Charlotin, keeps a list of legal cases in which someone relied on material that AI
made up, usually court cases that don't exist. On 22 December 2026 it had 2,470 cases. The real number is likely higher.</p>""",
            """<p><b>Money.</b> In 2025, the consumer group Which? asked six AI tools 40 questions. They scored between 55% and 71%. One
question had a planted mistake, a yearly limit of £25,000 instead of £20,000, and ChatGPT and Copilot didn't notice. In December
2026 we asked Claude Haiku 5.5 the same question three times, and it gave the £20,000 limit each time. That is a different, newer chatbot, so this
doesn't show how ChatGPT or Copilot would do today.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Helping professionals.</b> In 16 clinics in Kenya, AI checked the notes of some of the staff. Experts more often
rated their diagnoses and treatment plans as appropriate. But the number of patients who got worse or stayed ill was not clearly
different: about 2% in both groups.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Ask a question from your own field, where you already know the answer.
Leave out one important detail. Does the chatbot ask about it, or warn you? Then add the detail in a new chat, and compare.</div>""",
            """<p><b>Sources.</b> Bean and others, Nature Medicine, 9 Feb 2026, doi 10.1038/s41591-025-04074-y. Charlotin, AI Hallucination
Cases database, read on 22 Dec 2026. Which?, 18 Nov 2025. Agweyu and others, Nature Medicine, 26 June 2026, doi
10.1038/s41591-026-04503-6. The pages behind our ten questions are listed in <code>code/c11_advice/questions.py</code>.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A chatbot gives you 8 court cases to support your complaint. You look them up, and 3 don't exist. How many can you still consider using?",
             "answer": "5.", "why": "8 − 3 = 5. And read those five: a real case can still say something else than the chatbot claims.",
             "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“The study in Kenya proved that patients got better faster with AI.”",
             "answer": "False.", "why": "The notes were rated better, but there was no clear difference for patients.",
             "key": {"value": False}},
        ],
    },
]
