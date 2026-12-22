"""Study guide content for Can AI Really…?, episode 17: How to Judge Any AI Claim (series finale)

Build:  python framework/study_guide.py can-ai-really c17
Our simulation: code/c17_judge. The study and the news story are named with their dates in the text.
"""

LESSON = {
    "series": "Can AI Really…? Your opinion, built on facts",
    "label": "Episode 17",
    "title": "How to Judge Any AI Claim",
    "tagline": "Your opinion, built on facts",
    "duration": "2:42",
    "intro": """<p>“In real-world test, an AI model did better than doctors at diagnosing patients.” Is this headline true? This guide shows
six questions that work for any claim about AI. <b>Our verdict on the headline: partly.</b> The AI did better in this test. That doesn't
make it a better doctor.</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> nothing needed. Our simulation is in <code>code/c17_judge</code>. This
series is made with the help of Claude, an AI model by Anthropic, a company that sells AI and competes with OpenAI, whose model was
tested in this study. So check the sources yourself.</div>""",
}

CONCEPTS = [
    {
        "title": "Who, what, and compared with whom?",
        "segment": (7.5, 62.8),
        "figures": [{"t": 51.8, "caption": "The task, and what was not part of it."},
                    {"t": 62.6, "caption": "Who the doctors were."}],
        "body": [
            """<p><b>1. Who measured it?</b> Doctors and researchers from Boston and other cities tested o1, a model by OpenAI. OpenAI
didn't run the study. One of the authors works at Microsoft, which has invested in OpenAI. This doesn't make the result wrong. But when a
company tests its own product, look for a second test by somebody else.</p>""",
            """<p><b>2. What exactly was measured?</b> In the part about real patients, the AI and two doctors read the records of 76
people from an emergency room. Each listed up to five possible illnesses. Other doctors, who didn't know which list came from the AI,
scored the lists. Nobody was examined or treated by the AI.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>3. Compared with whom?</b> With two experienced doctors for internal medicine. They weren't emergency doctors. The
first headline of the news story got this wrong, and it was corrected the next day.</p>""",
            """<div class="box key"><b class="t">Key idea</b>“AI beats doctors” can mean many things. Say it again with the details: this
AI, this task, these doctors.</div>""",
        ],
        "exercises": [
            {"kind": "tf", "q": "“If a company tests its own AI, the result must be false.”",
             "answer": "False.", "why": "It can be right. But the company earns money with a good result, so a second, independent test is worth a lot.",
             "key": {"value": False}},
            {"kind": "number", "q": "A headline says: “AI makes half as many mistakes.” In the study, people made 8 mistakes in 200 cases. How many mistakes did the AI make?",
             "answer": "4.", "why": "Half of 8 is 4. That is 2% instead of 4%, which sounds much smaller than “half”.",
             "key": {"parts": [{"label": None, "value": 4, "tol": 0, "unit": ""}]}},
        ],
    },
    {
        "title": "Real life, and luck",
        "segment": (63.3, 104.9),
        "figures": [{"t": 86.1, "caption": "The first round, with the least information."},
                    {"t": 104.7, "caption": "What luck can do with 76 patients."}],
        "body": [
            """<p><b>4. Was the test like real life?</b> The patients were real, and their records were as messy as usual. That is better
than many other tests. But everybody got only text. A doctor at work can also look at the patient and ask questions. And in an
emergency, finding the name of the illness is only a part of the job.</p>""",
            """<p><b>5. Could it be luck?</b> In the first round, the AI was right, or very close, for 51 patients (67%), the better
doctor for 42 (55%), and the other one for 38 (50%).</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p>We simulated two doctors who are <i>equally</i> good. If all patients are equally hard, one of them leads by nine or more
in 16% of the tries. If some patients are harder for both, it is 5% to 8%. With ten times as many patients, such a lead almost never
happens by luck. The AI was ahead of both doctors, and it did well in the other tests of the study. So it's probably not just luck, but
don't trust the exact numbers too much.</p>""",
            """<div class="box key"><b class="t">Key idea</b>The smaller the test, the more luck matters. Always look for the number of
cases.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "The AI was right for 51 of 76 patients, and the second doctor for 38. How many patients is the lead?",
             "answer": "13.", "why": "51 − 38 = 13. A bigger lead is harder to explain with luck.",
             "key": {"parts": [{"label": None, "value": 13, "tol": 0, "unit": ""}]}},
            {"kind": "tf", "q": "“A lead of 10 percentage points means more in a test with 1,000 cases than in a test with 20 cases.”",
             "answer": "True.", "why": "With 20 cases, 10 percentage points are only 2 cases. That can easily be luck.",
             "key": {"value": True}},
        ],
    },
    {
        "title": "What it doesn't prove",
        "segment": (105.4, 157.2),
        "figures": [{"t": 116.5, "caption": "What the study doesn't show."},
                    {"t": 136.0, "caption": "All 16 verdicts of the series, December 2026."}],
        "body": [
            """<p><b>6. What does it not prove?</b> That AI can replace doctors. One of the authors, Raj Manrai, said that none of them
believe this. The study calls for new tests, in which doctors work with the AI and somebody checks whether patients really get better
care.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>The series.</b> Of our 16 questions, 4 got a “yes”, 8 “partly”, 2 “not yet” and 2 “we don't know yet”. None got a
plain “no”. These are our opinions, based on what was known in December 2026. AI changes fast, so some of them will soon be out of date.</p>""",
            """<div class="box key"><b class="t">Try it yourself</b>Find a headline about AI from this week, and ask:<br>
1. Who measured it, and who earns money with it?<br>
2. What exactly was measured?<br>
3. Compared with whom, or with what?<br>
4. Was the test like real life?<br>
5. Could it be luck? How many cases were there?<br>
6. What does it not prove?<br>
If the article doesn't answer them, look for the study. If there is no study, be careful.</div>""",
            """<p><b>Sources.</b> NPR, 30 April 2026, corrected on 1 May 2026. Brodeur, Buckley and others, Science, 30 April 2026, doi
10.1126/science.adz4433; details of the method from the earlier version, arXiv 2412.10849. Results of the first round as reported by
Gizmodo, 30 April 2026.</p>""",
        ],
        "exercises": [
            {"kind": "number", "q": "In our series, 8 of 16 questions got the answer “partly”. What percentage is that?",
             "answer": "50 percent.", "why": "8 ÷ 16 = 0.5. Many claims about AI are partly true.",
             "key": {"parts": [{"label": None, "value": 50, "tol": 0, "unit": "percent"}]}},
            {"kind": "tf", "q": "“An AI that is better at naming illnesses always leads to better care for patients.”",
             "answer": "False.", "why": "Maybe, but it has to be tested. Doctors might ignore the AI, or trust it when it is wrong.",
             "key": {"value": False}},
        ],
    },
]
